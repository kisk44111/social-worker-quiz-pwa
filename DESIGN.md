# Design System: 台灣社工師歷屆題庫 PWA（Warm Editorial Study UI）

> 依據 Google Stitch `design-md`、`enhance-prompt` 與 `taste-design` 語意設計規範建構。  
> 本文件為 `social-worker-quiz-pwa` 之單一視覺真相來源（Single Source of Truth），對應實作檔為 `design-system.css`，同時可直接供 Google Stitch MCP（`upload_design_md` / `create_design_system_from_design_md`）匯入延伸設計新畫面。

---

## 1. Visual Theme & Atmosphere（視覺氛圍與定位）

- **美學定位**：**Warm Editorial Study UI（溫暖學術閱讀質感）**——猶如置身於自然採光良好的現代人文圖書館書桌，結合紙本參考書的溫潤閱讀安定感與原生 iOS 應用的俐落微互動。
- **使用情境**：專為一邊工作、一邊準備台灣專技／公職社工師國家考試的在職考生設計，同時照顧三種高頻場景：
  1. **高密度閱讀**：長時間精讀 2,400 題法規詳解與 160 題「起・承・轉・合」長篇申論擬答，必須有效抑制螢幕眩光與視覺疲勞。
  2. **iPhone 單手通勤聽課**：單手拇指操作名師有聲課 MP3 播放器（快轉／倒退 15 秒、語速膠囊、進度拖曳、自動連播），視線可無縫跟讀擬答。
  3. **睡前暗色模式刷題**：低亮度下文字柔和不刺眼，對錯回饋清晰克制、無高飽和霓虹眩光。
- **密度與節奏**：Daily App Balanced（密度 5/10）——首屏節制留白、次要工具預設收合，重點資訊靠字重與紙面層次自然浮現，而非靠厚重框線堆疊。

---

## 2. Color Palette & Roles（日／夜間雙模式語意色票）

所有文字與互動元件皆嚴格通過 **WCAG AA（>= 4.5:1）** 對比度檢核，並避免使用刺眼純白（`#FFFFFF`）大面積底色與死黑（`#000000`）。

### 亮色模式（Warm Paper Editorial｜日間護眼暖紙白）

| 語意名稱（Descriptive Name） | 色碼（Hex） | CSS Token | 功能角色與設計理由 |
|---|---|---|---|
| **Warm Paper Canvas（護眼暖紙白）** | `#F5F1E8` | `--ds-bg` | 頁面主底色；模擬溫潤道林紙底，消除純白眩光 |
| **Soft Linen Surface（柔棉卡片白）** | `#FCFBF7` | `--ds-surface` | 題目卡片、擬答區塊與浮動控制列底色，與底紙形成柔和紙面浮起感 |
| **Sand Mist（溫潤霧沙）** | `#EDE8DC` | `--ds-surface-muted` | 膠囊標籤底、篩選器軌道、次要資訊底色 |
| **Parchment Hairline（淡羊皮細線）** | `#DFD9CB` | `--ds-border` | 1px 結構邊線與區塊分隔線，維持俐落而不搶眼 |
| **Warm Charcoal Ink（溫墨黑）** | `#1F2024` | `--ds-text` | 標題、題幹與擬答正文主色（對卡片底對比度 `15.8:1`） |
| **Muted Slate（沉靜石板灰）** | `#56534C` | `--ds-text-soft` | 題目出處、次要說明、時間戳與輔助文字（對比度 `7.6:1`） |
| **Deep Scholar Indigo（沉穩學術靛藍）** | `#34427A` | `--ds-primary` | 主按鈕、選中膠囊、進度條主色與專技社工師識別色（配白字 `9.2:1`） |
| **Indigo Paper Tint（淡靛藍柔底）** | `#EAEFF9` | `--ds-primary-soft` | 選項選中態底色、法條／核心理論高亮區塊底色 |
| **Muted Sage Green（沉靜鼠尾草綠）** | `#276356` | `--ds-accent` | 名師有聲課 MP3 播放控制、公職社工師識別、答對強調與「考點一句記」（配白字 `6.8:1`） |
| **Sage Mist Tint（淡鼠尾草柔底）** | `#E3F1EC` | `--ds-accent-soft` | 答對選項、已聽完徽章與考點一句記柔底（配 `#1B4D42` 文字 `8.4:1`） |
| **Warm Amber Ochre（琥珀暖棕）** | `#8A5311` | `--ds-warn` | 申論「轉」段徽章、續聽中標籤與盲測模式啟用態（配白字 `6.3:1`） |
| **Muted Terracotta（沉靜赭紅）** | `#A12E2E` | `--ds-danger` | 答錯狀態、選擇題反向題幹關鍵詞高亮（柔底 `#FBE7E5` 配 `#8C2323` `7.5:1`） |

### 暗色模式（Deep Charcoal Editorial｜夜間低眩光炭灰層次）

| 語意名稱（Descriptive Name） | 色碼（Hex） | CSS Token | 功能角色與設計理由 |
|---|---|---|---|
| **Deep Charcoal Canvas（深炭灰底）** | `#14161A` | `--ds-bg` | 夜間頁面底色；拒絕純黑 `#000000` 以減少 OLED 強烈反差疲勞 |
| **Elevated Slate Card（夜岩層次卡片）** | `#1C1F25` | `--ds-surface` | 主要卡片、題幹面板與詳解容器，輔以頂部微光內框區分層級 |
| **Deep Graphite Mist（深石墨次層）** | `#252932` | `--ds-surface-muted` | 膠囊標籤、進度軌道、折疊作答盒與搜尋框底色 |
| **Charcoal Hairline（暗炭細邊線）** | `#343946` | `--ds-border` | 克制 1px 結構邊界 |
| **Soft Alabaster（低眩光柔白）** | `#EEECE6` | `--ds-text` | 夜間主文色，微暖去藍光（對卡片底對比度 `14.2:1`） |
| **Warm Ash（暖灰次文）** | `#B7B3AA` | `--ds-text-soft` | 次要註記、出處與時間文字（對比度 `8.1:1`） |
| **Luminous Scholar Indigo（柔亮靛藍）** | `#8FA4FF` / `#445599` | `--ds-primary-ink` / `--ds-primary` | `#8FA4FF` 用於文字／邊框強調（`7.4:1`）；`#445599` 用於主按鈕底（配柔白 `6.8:1`） |
| **Night Sage（夜幕鼠尾草綠）** | `#5CC7AE` / `#225D50` | `--ds-accent-ink` / `--ds-accent` | `#5CC7AE` 用於音訊波形／進度／文字強調（`8.6:1`）；`#225D50` 用於播放按鈕底（`7.2:1`） |
| **Warm Gold Ochre（柔金琥珀）** | `#E5B756` / `#8F5312` | `--ds-star` / `--ds-warn` | 收藏星號與續聽進度提示（`9.5:1`），「轉」段與盲測底色 `#8F5312`（配白字 `5.9:1`） |
| **Soft Coral Ink（柔珊瑚紅）** | `#F29999` | `--ds-danger-ink` | 答錯狀態與反向題幹高亮（配深紅底 `#4A2326` 對比度 `8.2:1`） |

---

## 3. Typography Rules（繁體中文國考閱讀排版階層）

- **字體堆疊**：`-apple-system, BlinkMacSystemFont, "PingFang TC", "Noto Sans TC", "Heiti TC", sans-serif`（零外部字體網路阻塞，確保離線 PWA 秒開與 iOS 原生字體最佳渲染）。
- **數據與時間字體**：所有題號進度、倒數天數、音訊時間軸（`01:23 / 06:18`）一律啟用 `font-variant-numeric: tabular-nums`，杜絕播放時數字抖動。
- **字級與行高階層**：
  - **頂部導覽標題（Topbar Title）**：`17px`、`font-weight: 700`、緊密字距 `-0.01em`。
  - **題幹（Question Prompt）**：行動版 `19px～20px`／桌面版 `21px`、`line-height: 1.72`、`letter-spacing: 0.015em`，讓長題幹一眼掃讀重點。
  - **選擇題選項（Option Text）**：`16px`、`line-height: 1.65`、`font-weight: 500`，與 `A/B/C/D` 圓形字母徽章保持 `12px` 呼吸間距。
  - **詳解與申論「起・承・轉・合」內文**：`15.5px～16px`、`line-height: 1.82`、`letter-spacing: 0.02em`，搭配 `16px～20px` 卡片內距與每段 `14px` 留白，達成紙本講義般舒適閱讀節奏。
  - **法條／理論高亮區塊（Takeaway & Concept Chips）**：以淡鼠尾草／淡靛藍膠囊卡片包裹，字級 `13.5px～14.5px`、`font-weight: 650`，一眼辨識得分關鍵字。

---

## 4. Component Stylings（核心元件視覺與互動規範）

- **頂部導覽列（Topbar）與內嵌學習進度條**：
  - 採用半透明毛玻璃（`backdrop-filter: blur(20px) saturate(150%)`）搭配底緣 1px 細線；進入題目頁時於頂部導覽底緣無縫貼合 `3px` 細緻學習進度條（`#studyTopProgress`），即時反映作答進度且零額外高度佔用。
- **篩選與分類膠囊（Pill Tabs & Filter Chips）**：
  - 圓角全膠囊形狀（`border-radius: 999px`），高度不低於 `44px`；選中態採實心沉穩靛藍填滿與微幅點擊下壓回饋（`transform: scale(0.98)`），無浮誇光暈。
- **選擇題作答卡片（A / B / C / D Options）**：
  - 柔圓角卡片（`16px`）、內距 `15px 16px`、最小高度 `60px`。
  - **互動微動效**：點擊瞬態輕壓回饋（`transform: scale(0.992)`）；選中態以 2px 沉穩靛藍邊框＋淡靛藍紙底清晰鎖定；送出後答對以柔鼠尾草綠淡入呈現、答錯以柔赭紅邊框與柔和震動微提示標記，並將「核心判斷」、「正確答案與理由」、「✦ 考點一句記」與可摺疊「四選項逐項解析」分層呈現。
- **申論題「🎧 名師有聲課（MP3）」Podcast 級播放器（整合卡片 ＋ 底部浮動 Mini Player）**：
  - **整合控制卡（`.essay-sprint-bar`）**：比照 Apple Podcasts / Spotify 層次重新編排：
    1. 頂部識別列：膠囊狀態徽章（`🎧 名師有聲課`）＋題目短標＋右側「`✓ 已聽完`」切換膠囊。
    2. 全寬自訂進度軌道（Track + 雙端等寬時間戳 `0:00` / `6:18`）。
    3. 居中運輸控制列（Transport Controls）：`↺ 15s`（左）＋ 圓潤主播放／暫停焦點按鈕（中，鼠尾草綠高對比焦點）＋ `15s ↻`（右）＋ 次要停止鈕。
    4. 底部功能膠囊列：俐落分段式語速膠囊（`1.0x` / `1.25x` / `1.5x` / `1.75x`）＋「`🔁 自動連播下一題`」精緻開關膠囊。
  - **單手浮動底部 Mini Player（`#essayMiniPlayer`）**：
    - 懸浮圓角膠囊卡片（`18px`）、細膩磨砂底色、頂部 `3px` 鼠尾草漸層進度條，完整避開 iPhone Home Bar（`env(safe-area-inset-bottom)`）與桌面側邊欄（`264px`），所有控制鈕均達 `>= 44px` 拇指熱區。
- **申論「起・承・轉・合」四段卡片**：
  - 左側色彩細條識別（起＝靛藍 `#34427A`、承＝鼠尾草 `#276356`、轉＝琥珀 `#8A5311`、合＝深紫靛 `#564787`），保留寬裕內距與段落呼吸感。

---

## 5. Layout Principles & Mobile Safe Area（佈局與 iPhone 安全區域原則）

- **行動優先單欄流（Mobile-First `< 1000px`）**：嚴格零水平溢位（`scrollWidth <= clientWidth`），所有互動目標（按鈕、膠囊、`<select>`、返回、收藏星號）皆符合 Apple HIG `>= 44×44px` 最小觸控規範。
- **完整安全區域契約**：
  - 頂部導覽：`height: calc(56px + env(safe-area-inset-top))`、`padding-top: env(safe-area-inset-top)`。
  - 底部導覽與浮動 Mini Player：`bottom: calc(10px + env(safe-area-inset-bottom))`，並透過 `body[data-view="question"]` 與 `body.has-mini-player` 動態保留底部緩衝空間，確保按鈕、離線提示與 Home Bar 絕不重疊。
  - 橫向旋轉保護：`padding-left/right` 全面採用 `max(16px, env(safe-area-inset-left/right))`。
- **桌面雙欄書桌模式（`>= 1000px`）**：左側固定 `264px` 導覽側欄，右側題目與詳解／擬答採非對稱雙欄並排（`1.48fr : 0.78fr` 選擇題、`0.72fr : 1.4fr` 申論題），支援獨立捲動與右側 Sticky 固定。

---

## 6. Motion & Anti-Patterns（動效原則與禁止事項）

- **動效節制原則**：僅對 `transform`、`opacity`、`background-color`、`border-color` 套用 `150ms～220ms cubic-bezier(0.22, 1, 0.36, 1)` 滑順微動效，並完整尊重 `@media (prefers-reduced-motion: reduce)`。
- **嚴格反模式（NEVER DO）**：
  - 禁止高飽和 AI 霓虹紫藍漸層與刺眼外發光陰影（Neon Glow）。
  - 禁止大面積純白 `#FFFFFF`（亮色）與純黑 `#000000`（暗色）。
  - 禁止引入外部重型前端框架、CDN 字體或破壞既有 DOM ID 與離線 Service Worker 零依賴架構。
  - 禁止任何水平溢位或小於 `44px` 的行動端按鈕。

---

## 7. Stitch Enhanced Prompt Blueprint（供未來延伸畫面使用）

> 依 `enhance-prompt` 技能結構化輸出，可直接貼入 Google Stitch 產生同視覺家族的新頁面：

```markdown
A calm, high-legibility mobile-first study interface for Taiwanese Social Worker National Exam preparation, featuring a Warm Editorial Study aesthetic with an integrated Apple Podcasts-inspired lecture audio player.

**DESIGN SYSTEM (REQUIRED):**
- Platform: Mobile Web PWA (iPhone 15 Pro 393px primary, responsive desktop split-view)
- Theme: Warm Editorial Light & Deep Charcoal Dark dual mode
- Light Canvas: Warm Paper (#F5F1E8); Card Surface: Soft Linen (#FCFBF7); Border: Parchment Hairline (#DFD9CB)
- Dark Canvas: Deep Charcoal (#14161A); Card Surface: Elevated Slate (#1C1F25); Border: Charcoal Hairline (#343946)
- Primary Accent: Deep Scholar Indigo (#34427A light / #8FA4FF dark) for primary CTAs, active pill tabs, and progress bar
- Secondary Accent: Muted Sage Green (#276356 light / #5CC7AE dark) for MP3 lecture playback controls, correct state, and key takeaway highlights
- Typography: Traditional Chinese sans-serif (PingFang TC / Noto Sans TC), relaxed 1.75–1.85 line-height, tabular numerals for timers and question counters
- Geometry: Softly rounded cards (16px), full pill-shaped filter tabs and speed controls, 44px minimum touch targets, safe-area inset compliance

**Page Structure:**
1. **Top Navigation Bar:** Translucent frosted header with back button, concise title, and hairline 3px study progress bar along the bottom edge.
2. **Context & Pill Filters:** Compact pill metadata badges (Exam Track, Year/Session, Subject) and bookmark star.
3. **Core Study Card:** High-contrast question stem with reverse-cue emphasis and tactile A/B/C/D option cards, or structured 4-stage essay model answer cards (起・承・轉・合).
4. **Podcast-Style Lecture Player:** Full-width scrubbed timeline with timestamps, centered 15s skip + prominent play/pause transport bar, segmented 1.0x–1.75x speed pills, and lock-screen auto-advance toggle.
5. **Floating Single-Hand Mini Player:** Compact bottom glass capsule respecting iPhone Home Bar safe area.
```
