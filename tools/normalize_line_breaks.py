#!/usr/bin/env python3
"""Smart line-unwrap normalizer for Taiwan Social Worker Exam questions.json.

Fixes mid-sentence hard line breaks introduced by exam PDF text extraction while
preserving intentional paragraph breaks, structured lists, headings, and formulas.
"""

from __future__ import annotations

import argparse
import copy
import json
import os
import re
import tempfile
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATA_PATH = REPO_ROOT / "questions.json"

# Characters that legitimately terminate a sentence, clause heading, or structured block
SENTENCE_END_CHARS = frozenset("。！？：；」』）》】?!")

# Patterns indicating the start of a structural list item, section heading, or diagram row
STRUCTURAL_LINE_START_RE = re.compile(
    r"^(?:"
    r"[【●▪•※◦■□◆◇★☆▸▹►]"
    r"|#{1,6}\s"
    r"|[-*]\s+"
    r"|[①②③④⑤⑥⑦⑧⑨⑩⑪⑫]"
    r"|[\ue129-\ue140]"  # Exam PDF PUA circled/parenthesized sub-item glyphs
    r"|\d+[.、)）]"
    r"|\(\d+\)|（\d+）"
    r"|[（(][一二三四五六七八九十甲乙丙丁][）)]"
    r"|[一二三四五六七八九十甲乙丙丁][、.]"
    r"|[A-Da-d][.、)）:：「]"
    r"|[A-Za-z]\s*組[：:]"
    r"|[起承轉合][、：:｜]"
    r"|修正／補充"
    r"|請依下文回答"
    r"|案例[：:]"
    r"|情境[：:]"
    r"|表\s*\d"
    r")"
)

# Standalone heading lines whose trailing newline must always be preserved
HEADING_LINE_RE = re.compile(
    r"^(?:"
    r"#{1,6}\s+"
    r"|【[^】]+】$"
    r"|[一二三四五六七八九十]+[、.][^。！？，；]*$"
    r"|[（(][一二三四五六七八九十]+[）)][^。！？，；]*$"
    r")"
)

# Regression/math equation lines or experimental design diagram lines
FORMULA_OR_DIAGRAM_LINE_RE = re.compile(
    r"^(?:"
    r"[ŶŷYX]\s*[＝=]"
    r"|[A-Za-z]\s*組[：:]"
    r")"
)

# Bracket/quote orphan continuations caused by PDF wrap right after ）/」/』/》
ORPHAN_AFTER_CLOSE_RE = re.compile(
    r"^(?:"
    r"[，、。；：？！]"
    r"|（[A-Za-z]"
    r"|(?:的|之|等|與|和|及|中|所|在|對|為|是|而|並|或|將|由|以|於|係|乃|即|亦|且|但|卻|則|時|後|前|內|外)"
    r")"
)

ISOLATED_SCORE_RE = re.compile(r"^（\s*\d+\s*分\s*）$")
ASCII_ALNUM_RE = re.compile(r"[A-Za-z0-9]")
CJK_CHAR_RE = re.compile(r"[\u4e00-\u9fff\u3400-\u4dbf]")


def is_structural_line_start(line: str) -> bool:
    stripped = line.lstrip(" \t")
    if not stripped:
        return False
    return bool(STRUCTURAL_LINE_START_RE.match(stripped))


def is_heading_or_formula_line(line: str) -> bool:
    stripped = line.strip()
    if not stripped:
        return False
    if FORMULA_OR_DIAGRAM_LINE_RE.match(stripped):
        return True
    if HEADING_LINE_RE.match(stripped) and len(stripped) <= 45:
        return True
    return False


def is_broken_mid_sentence_pair(prev_line: str, next_line: str) -> bool:
    """Core predicate: True when prev_line -> next_line is a broken mid-sentence PDF wrap."""
    left = prev_line.rstrip(" \t")
    right = next_line.lstrip(" \t")
    if not left or not right:
        return False
    if is_heading_or_formula_line(left) or FORMULA_OR_DIAGRAM_LINE_RE.match(right):
        return False
    if is_structural_line_start(right):
        return False
    return left[-1] not in SENTENCE_END_CHARS


def should_unwrap_pair(prev_line: str, next_line: str, *, fix_bracket_orphans: bool = False, is_option: bool = False) -> bool:
    """Decide whether a single newline between two non-empty lines should be unwrapped."""
    if is_broken_mid_sentence_pair(prev_line, next_line):
        return True
    if not fix_bracket_orphans:
        return False
    left = prev_line.rstrip(" \t")
    right = next_line.lstrip(" \t")
    if not left or not right:
        return False
    if is_heading_or_formula_line(left) or FORMULA_OR_DIAGRAM_LINE_RE.match(right):
        return False
    # Orphan score tag on its own line, e.g. "...情況。\n（25 分）"
    if ISOLATED_SCORE_RE.match(right):
        return True
    # Wrap right after closing bracket/quote followed by punctuation or inline continuation
    if left[-1] in "）」』》)" and not is_structural_line_start(right):
        if ORPHAN_AFTER_CLOSE_RE.match(right):
            return True
        if is_option and left[-1] in "）)" and CJK_CHAR_RE.match(right[0]):
            return True
    return False


def join_unwrapped_lines(prev_line: str, next_line: str) -> str:
    """Join two unwrapped lines cleanly, preserving spaces between Latin/digits."""
    left = prev_line.rstrip(" \t")
    right = next_line.lstrip(" \t")
    if not left:
        return right
    if not right:
        return left

    last_ch = left[-1]
    first_ch = right[0]

    # Hyphenated English compound across line break (e.g., Esping-\nAndersen -> Esping-Andersen)
    if last_ch == "-" and len(left) >= 2 and ASCII_ALNUM_RE.match(left[-2]) and ASCII_ALNUM_RE.match(first_ch):
        return left + right

    # English initial/abbreviation period across line break (e.g., L.\nKohlberg -> L. Kohlberg)
    if last_ch == "." and len(left) >= 2 and ASCII_ALNUM_RE.match(left[-2]) and ASCII_ALNUM_RE.match(first_ch):
        return f"{left} {right}"

    # ASCII word/number to ASCII word/number -> single space
    if ASCII_ALNUM_RE.match(last_ch) and ASCII_ALNUM_RE.match(first_ch):
        return f"{left} {right}"

    # CJK <-> ASCII boundary -> single space (matches zh-TW typography)
    if (CJK_CHAR_RE.match(last_ch) and ASCII_ALNUM_RE.match(first_ch)) or (
        ASCII_ALNUM_RE.match(last_ch) and CJK_CHAR_RE.match(first_ch)
    ):
        return f"{left} {right}"

    # English comma/colon/semicolon followed by ASCII
    if last_ch in ",;:" and ASCII_ALNUM_RE.match(first_ch):
        return f"{left} {right}"

    # Default (CJK-CJK, CJK-punctuation, punctuation-CJK): join directly
    return left + right


def normalize_line_breaks(
    text: str,
    *,
    fix_bracket_orphans: bool = False,
    is_option: bool = False,
    unwrap_mid_sentence_blanks: bool = False,
) -> str:
    """Unwrap broken mid-sentence single newlines while preserving paragraph breaks & lists."""
    if not text or ("\n" not in text and "\r" not in text):
        return text

    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = normalized.split("\n")
    out_lines: list[str] = []

    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            # Optional rescue for PDF double-newline (exactly 1 blank line) inserted mid-sentence (e.g., 司法警\n\n察)
            if unwrap_mid_sentence_blanks and out_lines and out_lines[-1] != "":
                j = i
                while j < len(lines) and not lines[j].strip():
                    j += 1
                if j == i + 1 and j < len(lines) and is_broken_mid_sentence_pair(out_lines[-1], lines[j]):
                    out_lines[-1] = join_unwrapped_lines(out_lines[-1], lines[j])
                    i = j + 1
                    continue
            out_lines.append("")
            i += 1
            continue
        if out_lines and out_lines[-1] != "" and should_unwrap_pair(
            out_lines[-1], line, fix_bracket_orphans=fix_bracket_orphans, is_option=is_option
        ):
            out_lines[-1] = join_unwrapped_lines(out_lines[-1], line)
        else:
            out_lines.append(line)
        i += 1

    return "\n".join(out_lines)


def find_broken_line_breaks(text: str, *, check_mid_sentence_blanks: bool = False) -> list[dict[str, Any]]:
    """Detect remaining broken mid-sentence newlines in a text string."""
    if not text or "\n" not in text:
        return []
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    issues: list[dict[str, Any]] = []
    i = 0
    while i < len(lines) - 1:
        prev_line = lines[i]
        if not prev_line.strip():
            i += 1
            continue
        next_line = lines[i + 1]
        if next_line.strip():
            if is_broken_mid_sentence_pair(prev_line, next_line):
                issues.append(
                    {
                        "line": i + 1,
                        "before": prev_line.rstrip()[-24:],
                        "after": next_line.lstrip()[:24],
                    }
                )
            i += 1
        elif check_mid_sentence_blanks:
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j == i + 2 and j < len(lines) and is_broken_mid_sentence_pair(prev_line, lines[j]):
                issues.append(
                    {
                        "line": i + 1,
                        "before": prev_line.rstrip()[-24:],
                        "after": lines[j].lstrip()[:24],
                    }
                )
            i = j
        else:
            i += 1
    return issues


def normalize_question_bank(questions: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Normalize broken line breaks across all questions and return (updated_list, stats)."""
    updated = copy.deepcopy(questions)
    stats: dict[str, Any] = {
        "totalQuestions": len(updated),
        "touchedQuestions": 0,
        "promptFixedQuestions": 0,
        "promptFixedBreaks": 0,
        "optionsFixedQuestions": 0,
        "optionsFixedItems": 0,
        "optionsFixedBreaks": 0,
        "explanationFixedQuestions": 0,
        "explanationFixedBreaks": 0,
        "samples": [],
    }

    for q in updated:
        q_touched = False
        qid = q.get("id", "")

        # 1. prompt (題幹)
        old_prompt = q.get("prompt")
        if isinstance(old_prompt, str) and "\n" in old_prompt:
            new_prompt = normalize_line_breaks(
                old_prompt, fix_bracket_orphans=True, unwrap_mid_sentence_blanks=True
            )
            if new_prompt != old_prompt:
                removed = old_prompt.count("\n") - new_prompt.count("\n")
                q["prompt"] = new_prompt
                stats["promptFixedQuestions"] += 1
                stats["promptFixedBreaks"] += max(0, removed)
                q_touched = True
                if len(stats["samples"]) < 10 or "有效測量此概念" in old_prompt:
                    stats["samples"].append(
                        {"id": qid, "field": "prompt", "before": old_prompt, "after": new_prompt}
                    )

        # 2. options (A/B/C/D 選項)
        old_opts = q.get("options")
        if isinstance(old_opts, list) and old_opts:
            opt_changed = False
            new_opts = []
            for idx, opt in enumerate(old_opts):
                if isinstance(opt, str) and "\n" in opt:
                    new_opt = normalize_line_breaks(
                        opt, fix_bracket_orphans=True, is_option=True, unwrap_mid_sentence_blanks=True
                    )
                    if new_opt != opt:
                        removed = opt.count("\n") - new_opt.count("\n")
                        stats["optionsFixedItems"] += 1
                        stats["optionsFixedBreaks"] += max(0, removed)
                        opt_changed = True
                        if len(stats["samples"]) < 10:
                            stats["samples"].append(
                                {"id": qid, "field": f"options[{idx}]", "before": opt, "after": new_opt}
                            )
                    new_opts.append(new_opt)
                else:
                    new_opts.append(opt)
            if opt_changed:
                q["options"] = new_opts
                stats["optionsFixedQuestions"] += 1
                q_touched = True

        # 3. explanation (詳解 — 嚴格保留所有 5 段與條列結構，僅合併句中硬斷行)
        old_exp = q.get("explanation")
        if isinstance(old_exp, str) and "\n" in old_exp:
            new_exp = normalize_line_breaks(old_exp, fix_bracket_orphans=False, unwrap_mid_sentence_blanks=True)
            if new_exp != old_exp:
                removed = old_exp.count("\n") - new_exp.count("\n")
                q["explanation"] = new_exp
                stats["explanationFixedQuestions"] += 1
                stats["explanationFixedBreaks"] += max(0, removed)
                q_touched = True
                if len(stats["samples"]) < 12:
                    stats["samples"].append(
                        {"id": qid, "field": "explanation", "before": old_exp[:260], "after": new_exp[:260]}
                    )

        if q_touched:
            stats["touchedQuestions"] += 1

    return updated, stats


def atomic_write_compact_json(path: Path, data: Any) -> None:
    fd, tmp_name = tempfile.mkstemp(dir=str(path.parent), prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, separators=(",", ":"))
        os.replace(tmp_name, path)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="修復 questions.json 中 PDF 轉檔造成的句中異常硬斷行")
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA_PATH, help="題庫 JSON 路徑")
    parser.add_argument("--apply", action="store_true", help="實際原子寫回題庫（未加此旗標為乾跑預覽）")
    args = parser.parse_args(argv)

    with args.data.open("r", encoding="utf-8") as fh:
        questions = json.load(fh)

    updated, stats = normalize_question_bank(questions)

    # Post-check remaining broken breaks across MC prompt & options & explanations
    rem_prompt = sum(len(find_broken_line_breaks(q.get("prompt") or "")) for q in updated if q.get("type") == "multipleChoice")
    rem_essay_prompt = sum(len(find_broken_line_breaks(q.get("prompt") or "")) for q in updated if q.get("type") == "essay")
    rem_opts = sum(
        len(find_broken_line_breaks(o or ""))
        for q in updated
        for o in (q.get("options") or [])
    )
    rem_exp = sum(len(find_broken_line_breaks(q.get("explanation") or "")) for q in updated)

    print(
        f"掃描完成（共 {stats['totalQuestions']} 題）｜受影響題數：{stats['touchedQuestions']} 題\n"
        f"  - 題幹（prompt）：修復 {stats['promptFixedQuestions']} 題（共 {stats['promptFixedBreaks']} 處硬斷行）\n"
        f"  - 選項（options）：修復 {stats['optionsFixedQuestions']} 題／{stats['optionsFixedItems']} 個選項（共 {stats['optionsFixedBreaks']} 處硬斷行）\n"
        f"  - 詳解（explanation）：修復 {stats['explanationFixedQuestions']} 題（共 {stats['explanationFixedBreaks']} 處硬斷行）\n"
        f"  - 清洗後殘留異常硬斷行：選擇題題幹={rem_prompt}、申論題幹={rem_essay_prompt}、選項={rem_opts}、詳解={rem_exp}"
    )

    if args.apply:
        atomic_write_compact_json(args.data, updated)
        print(f"✓ 已原子寫回：{args.data}")
    else:
        print("[DRY-RUN] 未修改任何檔案；請加上 --apply 執行實際寫入。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
