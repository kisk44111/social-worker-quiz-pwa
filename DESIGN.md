# Design System: 台灣社工師歷屆題庫 PWA（Readwise Paper × Linear × Apple Podcasts Editorial v40）

> **Stitch Project ID**: `projects/10896917423650802066`（`Taiwan Social Worker Exam Study App`）
> **Stitch Design System**: `assets/5493123281366115971`（`Readwise Paper Editorial v40`）
> **Stitch Reference Screen**: `screens/27149e280b7f44a290058d80c1c576a6`
> 本文件為 `social-worker-quiz-pwa` 之單一視覺設計規範（Single Source of Truth），對應實作檔為 `design-system.css`（`build=40`）。

---

## 1. Visual Theme & Atmosphere（視覺氛圍與定位）

- **美學定位**：結合 **Readwise Reader（雜誌級長文沉浸閱讀）**、**Linear（去生硬邊框、深邃午夜藍黑與頂緣微光層次）** 與 **Apple Podcasts（底部毛玻璃懸浮媒體控制島）** 的現代行動端精品學習應用。
- **核心原則——把 75%+ 首屏空間還給題目與內容**：
  - 徹底告別「表單控制項堆滿首屏、盒子套盒子」的舊式網頁感。
  - 首頁以單行毛玻璃頂列、緊湊單行倒數儀表條、橫向可滑動考科膠囊與焦點行動卡片取代厚重堆疊區塊。
  - 申論題頁將控制工具壓縮至頁頂 `44px` 極簡工具膠囊條，把所有音訊播放控制收斂至底部毛玻璃懸浮控制島，讓申論題幹與「起・承・轉・合」垂直時間軸擬答第一眼直接佔據 75% 以上螢幕視區。

---

## 2. Color Palette & Roles（日／夜間雙模式語意色票）

### 亮色模式（Readwise Paper Editorial — 去生硬灰框、環境光浮起紙面）

| 語意名稱 | 色碼（Hex / RGBA） | CSS Token | 功能角色 |
|---|---|---|---|
| **Ivory Paper Canvas（溫潤象牙紙白）** | `#F8F6F1` | `--bg-canvas` | 頁面主底色，柔化眩光營造紙本閱讀感 |
| **Pure Editorial Card（無框浮起白卡）** | `#FFFFFF` | `--bg-surface` | 卡片與互動面板底色，以環境光陰影分層、取消生硬 `1px solid` 灰框 |
| **Warm Mist（溫潤柔霧）** | `#F2EFE8` | `--bg-surface-subtle` | 語速膠囊、次要按鈕、進度軌道與金句底色 |
| **Navy Ink（深海軍墨色）** | `#171923` | `--ink-primary` | 題幹大標與正文主色（對比度 `16.4:1`） |
| **Muted Slate（沉靜石板灰）** | `#52586A` | `--ink-secondary` | 題目出處、時間軸與輔助說明（對比度 `7.1:1`） |
| **Royal Scholar Indigo（沉穩皇家靛藍）** | `#2E3B78` | `--accent-indigo` | 主行動鍵、選中膠囊、時間軸錨點與進度主色（對白字 `10.1:1`） |
| **Muted Sage Green（溫潤鼠尾草綠）** | `#1F6A5A` | `--accent-sage` | 法條高亮膠囊、自動連播發光燈、答對狀態與考點金句（對白字 `6.4:1`） |
| **Muted Crimson（柔緋紅警示）** | `#B83B4B` | `--semantic-wrong` | 答錯狀態與反面題幹高亮（柔底 `rgba(184,59,75,0.08)`） |
| **Warm Amber（溫潤琥珀）** | `#9A6218` | `--semantic-amber` | 申論「轉」段、續聽進度與盲測提醒 |

### 暗色模式（Linear / Raycast Midnight Obsidian — 深邃午夜藍黑＋頂緣微光）

| 語意名稱 | 色碼（Hex / RGBA） | CSS Token | 功能角色 |
|---|---|---|---|
| **Midnight Obsidian（午夜藍黑）** | `#0F1117` | `--bg-canvas` | 夜間主底色，深邃沉靜不死黑 |
| **Elevated Obsidian（微浮夜曜石）** | `#161922` | `--bg-surface` | 浮起卡片底色，搭配 `rgba(255,255,255,0.075)` 細邊與頂緣微光 `inset 0 1px 0 rgba(255,255,255,0.06)` |
| **Graphite Surface（石墨次層）** | `#1D212E` | `--bg-surface-subtle` | 膠囊、搜尋輸入框、軌道與次要區塊 |
| **Starlight Alabaster（星光柔白）** | `#ECEEF4` | `--ink-primary` | 低眩光主文色（對比度 `14.8:1`） |
| **Cool Ash（冷霧銀灰）** | `#9CA3B8` | `--ink-secondary` | 輔助標註與時間軸（對比度 `7.0:1`） |
| **Luminous Indigo（克制柔靛光）** | `#7B93FF` | `--accent-indigo` | 夜間主強調色、進度條與選中膠囊 |
| **Soft Emerald Sage（低眩光翡翠綠）** | `#4FD1B5` | `--accent-sage` | 夜間法條膠囊、連播微光燈、答對狀態與考點金句 |
| **Soft Coral Rose（柔珊瑚紅）** | `#F27282` | `--semantic-wrong` | 夜間答錯狀態與反面題幹高亮 |

---

## 3. Typography Hierarchy（雜誌級繁體中文排版系統）

- **襯線標題字體（`--font-editorial`）**：`'Noto Serif TC', 'Songti TC', 'PMingLiU', Georgia, serif`
  - 用於申論題幹大標（`20px–22px`, `font-weight: 700`, `line-height: 1.52`）、申論「起・承・轉・合」段落標（`17px`）、首頁雜誌標題與考點金句。
- **現代無襯線正文（`--font-sans`）**：`'Noto Sans TC', -apple-system, BlinkMacSystemFont, 'PingFang TC', sans-serif`
  - 選擇題題幹（`17px–19px`, `line-height: 1.68`）、選項（`16px`, `line-height: 1.62`）、詳解與申論長文內文（`15.5px–16.5px`, `line-height: 1.86`, `letter-spacing: 0.02em`）。
- **等寬數字（`tabular-nums`）**：強制套用於倒數天數、題號進度（`12 / 40`）與音訊時間軸（`01:42 / 06:18`）。
- **離線無阻斷策略**：以 `display=swap` 載入 Google Fonts，有網路時呈現完整襯線美學，離線環境零阻塞退回系統原住民繁體字體。

---

## 4. Core Interface Architecture（四大重構版面）

1. **極簡毛玻璃頂列 ＋ 橫滑考科膠囊首頁**：單行毛玻璃 Header（`backdrop-filter: blur(20px) saturate(180%)`）＋ 精簡雙軌分段膠囊 ＋ 單行緊湊倒數儀表條 ＋ 焦點學習入口 ＋ 橫向可滑動考科膠囊列（`overflow-x: auto`）＋ 2 行緊湊搜尋與橫滑篩選列。
2. **選擇題沉浸刷題卡**：無生硬灰框浮起選項卡、左側圓形字母徽章、點擊彈性縮放（`transform: scale(0.985)`）；作答後以無毛邊 `::before` 垂直色條呈現結構化詳解，並自動將《法規名稱》、條號與社工理論渲染為精緻高亮膠囊（`.law-chip` / `.law-chip.is-theory`）。
3. **申論題「起・承・轉・合」垂直時間軸閱讀**：頂部 `44px` 極簡閱讀工具膠囊條；題幹直接以襯線大字號排於畫布上；擬答以左側垂直時間軸引導線（Vertical Timeline Accent）串聯 `起｜破題定調`、`承｜理論法規`、`轉｜實務反思`、`合｜政策收尾` 四大階段節點。
4. **Apple Podcasts 級底部毛玻璃懸浮控制島（Floating Glass Control Island）**：固定於底部安全區域上方（`bottom: calc(10px + env(safe-area-inset-bottom))`），整合 4 柱動態聲波指示器（`.eq-bars`）、平滑可拖曳進度條、圓形大尺寸播放／暫停主按鈕、精繪 `-15s / +15s` SVG 圖示、分段語速膠囊（`1.0x～1.75x`）與翡翠發光「自動連播」狀態燈，支援一鍵收合／展開。

---

## 5. Anti-Patterns & Accessibility Guardrails

- 禁止盒子套盒子與生硬 `1px solid` 灰框堆積；禁止純黑 `#000000`；禁止任何水平溢位（`scrollWidth <= clientWidth`）。
- 全行動互動目標遵守 Apple HIG `>= 44×44px`；遵守 `prefers-reduced-motion: reduce`；單一常駐 `<audio id="essayLectureAudio">` 零 `crossorigin` 維持 iPhone 鎖屏無縫自動連播。
