# Paperluz · 全球與台灣紙業產業情報平台
> **Global Pulp & Paper Industry Intelligence Hub & Automated Market Analytics**  
> 發行機構：光網資訊 Luznet ∕ Paperluz 產業情報  
> 官方即時入口網站：[https://waatax.github.io/Paper/](https://waatax.github.io/Paper/) ｜ [English Edition](https://waatax.github.io/Paper/EN/)

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Online%20Active-brightgreen.svg)](https://waatax.github.io/Paper/)
[![Weekly Issues](https://img.shields.io/badge/Weekly%20Reports-Issue%20001--019%20Published-blue.svg)](./Reports/)
[![Formats](https://img.shields.io/badge/Formats-HTML%20%7C%20Markdown%20%7C%20A4%20PDF-orange.svg)](./Reports/)
[![Bilingual](https://img.shields.io/badge/Language-繁體中文%20%7C%20English-purple.svg)](./EN/)
[![Zero-Gap PDF](https://img.shields.io/badge/PDF-A4%20Zero--Gap%20Print-success.svg)](./Reports/)

---

## 📌 平台核心定位 (Overview)

**Paperluz** 是專為造紙、包裝、紙商與印刷產業打造的現代化產業情報資料庫與自動化播報平台。涵蓋國際木漿、美廢、工紙調價、食品包裝（紙袋/紙杯/紙模塑/折疊盒）、地緣能源油價、台廠營收財報與歐盟 PPWR / EUDR 法規全鏈分析。

### 🌟 核心特色 (Key Features)

1. **雙語官方門戶 (Bilingual GitHub Pages Portal)**：
   - 繁體中文版：[`index.html`](https://waatax.github.io/Paper/)
   - 英文國際版：[`EN/index.html`](https://waatax.github.io/Paper/EN/)
   - 支援深色模式 (Dark)、明亮模式 (Light) 與紙質閱讀模式 (Paper Texture)。
2. **每週電子報訂閱專區 (Newsletter Mail List)**：
   - 採用頂級電子報 UX（Substack / Morning Brew 標竿），支援繁體中文、英文國際版及雙語全訂三軌分流。
   - 整合企業信箱防錯校驗、蜜罐防機器人攻擊、迎新 A4 PDF 交付好禮與頁尾快速訂閱列。
3. **即時大宗行情跑馬燈 (Live Market Ticker)**：
   - 國際長纖 (NBSK)、短纖 (BHKP)、美廢 (US OCC 11#)、上海期貨、布蘭特原油、SCFI 貨櫃運價、台廠營收等數據。
4. **週報檔案庫與內建閱讀器 (Issue Archives & Modal Reader)**：
   - 支援即時關鍵字搜尋與分類標籤過濾。
   - 內建 In-App Modal Reader，一鍵在線閱讀 HTML 完整報告、下載 A4 Zero-Gap 專業 PDF 或檢視 Markdown 原文。
5. **大宗產業鏈六大核心連續動態雷達 (Continuous Market Radar)**：
   - 連續時序追蹤涵蓋：1. 國際紙漿價格與長短纖價差走勢 (Suzano 12月全球漲價 +$20~$50 × PT RAPP 停工：12/3 NBSK 4,950 / BHKP 4,683 / SP2701 回挫 4,628 元 / 價差 267 元 / 港存 212.7 萬噸)、2. 全球紙品價格與原料利差 ($845 極值 × IP 12/3 拍板 0.359357 ADS 換股比、12/7 SMDS 上市 × 玖龍/理文/榮成/五洲 12/5–10 分批漲牛瓦 +50 元)、3. 地緣能源與台廠蒸氣成本 (美庫存激增壓回 Brent $92.94 / WTI $84.36 / 秦煤 CCI5500 1,017 元 / 台廠 SRF 50.4% 鎖蒸氣 NT$732)、4. 全球海運運價指數 (12/3 BDI 飆破 3,229 點逾兩月高 × SCFI 守 3,569.5 點且歐線 PSS 強漲)、5. 核心外匯匯率走勢 (USD/TWD 32.940, USD/CNY 6.6600, EUR/USD 1.0820, USD/BRL 週升 5.6% 至 5.6000)、6. 台灣四大紙廠月營收與財報 (榮成 12/3 提前完成第 30 次庫藏股 1,000 萬股、四雄靜待 12/10 公布 11 月正式營收)。
6. **毛利敏感度動態試算器 (Sensitivity Simulator)**：
   - 即時模擬美廢進價、工紙售價與每噸蒸汽能耗成本對毛利率的影響。
7. **全球法規倒數雷達 (Regulatory Milestones)**：
   - 歐盟 PPWR 包裝法規、EUDR 森林砍伐規章、PFAS / PFHxA 無毒化禁令、台灣碳費徵收進程即時倒數。
8. **食品包裝與紙袋/紙模塑專屬專欄 (Food Packaging & Molded Fiber Column)**：
   - 深度聚焦台灣在地紙容器（年耗 80 億個）全紙水性阻隔塗層替塑減碳轉型進程（華紙益利疊、正隆、捷比達、富利康）。
   - 全球多國連動掃描：中國白卡漲價潮與外賣包裝、日本超商脫塑與 The Pack 原紙採購、美國 QSR 龍頭 FSC 紙袋替塑、紐澳 APCO 國家標準與東南亞 SCGP 永續塗層板塊。

---

## 📂 目錄結構 (Directory Layout)

```
Paperluz/
├── .github/
│   └── workflows/
│       ├── deploy.yml                       ← GitHub Actions Pages 自動部署工作流
│       └── weekly_newsletter.yml            ← 每週五自動派送電子報工作流 (定時/手動)
├── .nojekyll                                ← 確保 GitHub Pages 繞過 Jekyll 靜態建置
├── index.html                               ← 繁體中文官方門戶首頁 (含電子報訂閱專區)
├── 404.html                                 ← 自訂 404 頁面 (支援雙語與暗色主題)
├── README.md                                ← 專案主說明文件
├── paperluz.md                              ← Paperluz 系統架構與業務規格書
├── convert_pdf.py                           ← 統一 Markdown / HTML 至 A4 PDF 轉檔引擎
├── search_paper_news.py                     ← 全球與亞洲紙業新聞每週自動聚合引擎 (支援 --save / --quiet)
├── EN/
│   └── index.html                           ← 英文官方門戶首頁 (English Edition)
└── Reports/
    ├── README.md                            ← 報告規範與標準範本規格
    ├── SOP_Weekly_News_Aggregation.md       ← 全球與亞洲紙業情報每週自動聚合標準作業程序 (SOP v2.0)
    ├── Paperluz_Newsletter_Template_Spec.md ← 視覺排版規格書 (v14.0，登錄食品包裝專欄與 12 大章節標準架構)
    ├── build_report.py                      ← 週報產製管線主腳本
    ├── send_newsletter.py                   ← 雙語電子報自動派送引擎 (支援 SMTP/Dry-run)
    ├── build_pdf.py                         ← Edge 無頭列印 PDF 產製器
    ├── templates/
    │   ├── report_template.html             ← 黃金 HTML 模板
    │   └── report_template.md               ← 黃金 MD 模板
    ├── data/
    │   ├── price_series.csv                 ← 大宗價格時序資料庫
    │   ├── company_monthly_revenue.csv      ← 台灣紙廠月營收資料庫
    │   ├── subscribers_zh.csv               ← 中文電子報訂閱名冊
    │   ├── subscribers_en.csv               ← 英文電子報訂閱名冊
    │   └── paperluz.db                      ← SQLite 產業關聯資料庫
    ├── PaperLuz-001_2026-07-31.{html,md,pdf}
    ├── PaperLuz-001_2026-07-31_EN.{html,md,pdf}
    ├── PaperLuz-002_2026-08-07.{html,md,pdf}
    ├── PaperLuz-002_2026-08-07_EN.{html,md,pdf}
    ├── PaperLuz-003_2026-08-14.{html,md,pdf}
    ├── PaperLuz-003_2026-08-14_EN.{html,md,pdf}
    ├── PaperLuz-004_2026-08-21.{html,md,pdf}
    ├── PaperLuz-004_2026-08-21_EN.{html,md,pdf}
    ├── PaperLuz-005_2026-08-28.{html,md,pdf}
    ├── PaperLuz-005_2026-08-28_EN.{html,md,pdf}
    ├── PaperLuz-006_2026-09-04.{html,md,pdf}
    ├── PaperLuz-006_2026-09-04_EN.{html,md,pdf}
    ├── PaperLuz-007_2026-09-11.{html,md,pdf}
    ├── PaperLuz-007_2026-09-11_EN.{html,md,pdf}
    ├── PaperLuz-008_2026-09-18.{html,md,pdf}
    ├── PaperLuz-008_2026-09-18_EN.{html,md,pdf}
    ├── PaperLuz-009_2026-09-25.{html,md,pdf}
    ├── PaperLuz-009_2026-09-25_EN.{html,md,pdf}
    ├── PaperLuz-010_2026-10-02.{html,md,pdf}
    ├── PaperLuz-010_2026-10-02_EN.{html,md,pdf}
    ├── PaperLuz-011_2026-10-09.{html,md,pdf}
    ├── PaperLuz-011_2026-10-09_EN.{html,md,pdf}
    ├── PaperLuz-012_2026-10-16.{html,md,pdf}
    ├── PaperLuz-012_2026-10-16_EN.{html,md,pdf}
    ├── PaperLuz-013_2026-10-23.{html,md,pdf}
    ├── PaperLuz-013_2026-10-23_EN.{html,md,pdf}
    ├── PaperLuz-014_2026-10-30.{html,md,pdf}
    ├── PaperLuz-014_2026-10-30_EN.{html,md,pdf}
    ├── PaperLuz-015_2026-11-06.{html,md,pdf}
    ├── PaperLuz-015_2026-11-06_EN.{html,md,pdf}
    ├── PaperLuz-016_2026-11-13.{html,md,pdf}
    ├── PaperLuz-016_2026-11-13_EN.{html,md,pdf}
    ├── PaperLuz-017_2026-11-20.{html,md,pdf}
    ├── PaperLuz-017_2026-11-20_EN.{html,md,pdf}
    ├── PaperLuz-018_2026-11-27.{html,md,pdf}
    ├── PaperLuz-018_2026-11-27_EN.{html,md,pdf}
    ├── PaperLuz-019_2026-12-04.{html,md,pdf}
    └── PaperLuz-019_2026-12-04_EN.{html,md,pdf}
```

---

## 🚀 出刊清單 (Published Issues)

| 期數 | 出刊日期 | 中文版 (HTML / PDF / MD) | 英文版 (HTML / PDF / MD) | 主題焦點 |
|:---:|:---:|:---:|:---:|:---|
| **019** | 2026-12-04 | [HTML](./Reports/PaperLuz-019_2026-12-04.html) · [PDF](./Reports/PaperLuz-019_2026-12-04.pdf) · [MD](./Reports/PaperLuz-019_2026-12-04.md) | [HTML](./Reports/PaperLuz-019_2026-12-04_EN.html) · [PDF](./Reports/PaperLuz-019_2026-12-04_EN.pdf) · [MD](./Reports/PaperLuz-019_2026-12-04_EN.md) | Suzano 12 月全球闊葉漿提漲（歐美 +$50 / 中國 +$20 / 其餘亞洲 +$30）共振 PT RAPP 停工（12/3 NBSK 4,950 / BHKP 4,683，惟 SP2701 重挫 2.61% 收 4,628 元、港存 212.7 萬噸）× 中國玖龍/理文/榮成/五洲 12/5–10 分批漲牛瓦 +50 元（國廢止穩 1,466、白卡橫盤 3,700、博匯 12/7 表決 7.02 億售廠）× 12/3 BDI 飆破 3,229 點創逾兩月高、SCFI 守 3,569.5 點、美原油庫存激增壓回 Brent $92.94 × IP 12/3 確認 DS Smith 換股比 (0.359357 ADS) 12/7 SMDS 倒數 3 天 × 歐盟 12/1 達成 PPWR (<1噸豁免) 與 CBAM 417 品協議 × 榮成 12/3 完畢第 30 次庫藏股 1,000 萬股 × EUDR 最後 26 天 |
| **018** | 2026-11-27 | [HTML](./Reports/PaperLuz-018_2026-11-27.html) · [PDF](./Reports/PaperLuz-018_2026-11-27.pdf) · [MD](./Reports/PaperLuz-018_2026-11-27.md) | [HTML](./Reports/PaperLuz-018_2026-11-27_EN.html) · [PDF](./Reports/PaperLuz-018_2026-11-27_EN.pdf) · [MD](./Reports/PaperLuz-018_2026-11-27_EN.md) | IP 董事會拍板分拆 DS Smith 並鎖定 $20 億減債 × 山鷹國際獲白衣騎士 3.66 億溢價 28% 要約解圍 11/26 漲停 × APRIL 捍衛營運、生意社 11/26 針葉漿強彈至 4,867 元 / 闊葉漿 4,640 元 × BDI 破三千收 3,107 點、布蘭特原油彈至 $94.61 × Copec 淨利 +45.6% / Arauco $4.7 億售林 × 正隆與永豐餘奪 TCSA/BSI 淨零大獎（台廠 SRF 首破 50.2%）× 歐盟 EUDR 最後 33 天倒數 |
| **017** | 2026-11-20 | [HTML](./Reports/PaperLuz-017_2026-11-20.html) · [PDF](./Reports/PaperLuz-017_2026-11-20.pdf) · [MD](./Reports/PaperLuz-017_2026-11-20.md) | [HTML](./Reports/PaperLuz-017_2026-11-20_EN.html) · [PDF](./Reports/PaperLuz-017_2026-11-20_EN.pdf) · [MD](./Reports/PaperLuz-017_2026-11-20_EN.md) | 印尼震撼撤銷 APRIL 旗下 PT RAPP 338,536 公頃林地許可（針闊價差急縮至 205 元）× 巴西 Klabin 35 萬噸牛皮紙廠鍋爐爆炸急停工 × 正隆越南平陽廠突破百萬噸產能里程碑 × 永豐餘/華紙聯合法說警示大陸工紙無漲價空間 × 山鷹國際跌破 1 元緊急停牌 × CMPC 巴西廠 $6.7 億竣工、Arauco $4.7 億售林 × SCFI 美東失守 $9,000 |
| **016** | 2026-11-13 | [HTML](./Reports/PaperLuz-016_2026-11-13.html) · [PDF](./Reports/PaperLuz-016_2026-11-13.pdf) · [MD](./Reports/PaperLuz-016_2026-11-13.md) | [HTML](./Reports/PaperLuz-016_2026-11-13_EN.html) · [PDF](./Reports/PaperLuz-016_2026-11-13_EN.pdf) · [MD](./Reports/PaperLuz-016_2026-11-13_EN.md) | 華紙 27.8 億元出售觀音廠予元太（估 Q4 處分利益 13.3 億拚全年轉盈）× 台廠 10 月營收與 Q3 財報全員出爐：正隆 EPS 1.86 (+994%)、永豐餘 EPS 1.33 (+53.5%) × Suzano 11/11 正式調漲中國與亞洲闊葉漿（價差縮至 270 元）× CMPC 揭露 $7.85 億資產剝離計畫 × 日本大王製紙 H1 營益超預期 73%、The Pack Q3 利益 +37% × 歐盟 CEN 核准 PPWR 生物可降解新標 |
| **015** | 2026-11-06 | [HTML](./Reports/PaperLuz-015_2026-11-06.html) · [PDF](./Reports/PaperLuz-015_2026-11-06.pdf) · [MD](./Reports/PaperLuz-015_2026-11-06.md) | [HTML](./Reports/PaperLuz-015_2026-11-06_EN.html) · [PDF](./Reports/PaperLuz-015_2026-11-06_EN.pdf) · [MD](./Reports/PaperLuz-015_2026-11-06_EN.md) | 美國司法部 (DOJ) 向 IP / SW / PCA / Cascades 發出反壟斷大陪審團傳票 × IP 倫敦資本市場日揭曉 DS Smith 分拆藍圖（€80 億營收、€4.8 億綜效）× Mercer 啟動 $12.75 億債轉股重組獲注資 $4 億 × 布蘭特原油飆逼百元 ($98.32)，王子砍營益 25%、日本製紙永久停八代線認損 151 億日圓 × Suzano Q3 營收 +36% × 榮成前 10 月轉盈 6.06 億 |
| **014** | 2026-10-30 | [HTML](./Reports/PaperLuz-014_2026-10-30.html) · [PDF](./Reports/PaperLuz-014_2026-10-30.pdf) · [MD](./Reports/PaperLuz-014_2026-10-30.md) | [HTML](./Reports/PaperLuz-014_2026-10-30_EN.html) · [PDF](./Reports/PaperLuz-014_2026-10-30_EN.pdf) · [MD](./Reports/PaperLuz-014_2026-10-30_EN.md) | 全球漿王 Suzano 宣告 11 月起歐美闊葉漿再漲 $50/噸（歐洲牌價衝上 $1,410/噸）× 陸龍頭太陽紙業前三季歸母淨利大增 16.88%（Q3 淨利 9.21 億元）× 北美包裝雙雄業績分化：Smurfit Westrock Q3 因成本通膨重挫 10% 對比 PCA 93% 稼動率強勁變現 × 國際紙業 IP Q3 法說會證實加速推進 EMEA 業務倫敦分拆或 60 億美元出售 × 歐盟 PFHxA 禁令執法邁入常態化、華紙「益利疊」與眾鑫印尼 5 萬噸紙模塑外銷爆單 × 布蘭特原油於 $73.80 築底、台廠生質能替代率升至 49.2% 穩鎖蒸氣成本 NT$718 |
| **013** | 2026-10-23 | [HTML](./Reports/PaperLuz-013_2026-10-23.html) · [PDF](./Reports/PaperLuz-013_2026-10-23.pdf) · [MD](./Reports/PaperLuz-013_2026-10-23.md) | [HTML](./Reports/PaperLuz-013_2026-10-23_EN.html) · [PDF](./Reports/PaperLuz-013_2026-10-23_EN.pdf) · [MD](./Reports/PaperLuz-013_2026-10-23_EN.md) | 北美箱板紙龍頭 PCA Q3 財報獲利超預期（驗證 $840 歷史峰頂利差轉化現金流）× 歐盟 PFHxA 全氟己酸禁令 10/18 正式強制生效開罰 × 售價走揚 華紙逆勢強漲 × 陸工紙龍頭兩輪提漲（+100元）全面落地雙十一補貨引爆國廢回升 × 台灣老紙廠以蕉麻紙紗躍登巴黎世家精品供應鏈 × 布蘭特原油於 $74 築底、台廠生質能替代率升至 49.0% 鎖定蒸氣成本 NT$718 |
| **012** | 2026-10-16 | [HTML](./Reports/PaperLuz-012_2026-10-16.html) · [PDF](./Reports/PaperLuz-012_2026-10-16.pdf) · [MD](./Reports/PaperLuz-012_2026-10-16.md) | [HTML](./Reports/PaperLuz-012_2026-10-16_EN.html) · [PDF](./Reports/PaperLuz-012_2026-10-16_EN.pdf) · [MD](./Reports/PaperLuz-012_2026-10-16_EN.md) | 歐盟 PFHxA 禁令最後 48 小時生效 × 美緬因州控告 Huhtamaki 與 Sappi 污染水源 × 台灣四大紙廠 9 月營收全員出爐與雙 11 二輪提價 × IP 啟動 DS Smith 歐洲業務分拆或 60 億美元出售雙軌評估 × 日本製紙無鋁無塑內側印刷紙盒問世 |
| **011** | 2026-10-09 | [HTML](./Reports/PaperLuz-011_2026-10-09.html) · [PDF](./Reports/PaperLuz-011_2026-10-09.pdf) · [MD](./Reports/PaperLuz-011_2026-10-09.md) | [HTML](./Reports/PaperLuz-011_2026-10-09_EN.html) · [PDF](./Reports/PaperLuz-011_2026-10-09_EN.pdf) · [MD](./Reports/PaperLuz-011_2026-10-09_EN.md) | 台灣工紙雙雄 9 月營收創高獲利翻正 × 歐盟 PFHxA 禁令最後 9 天倒數 × 巴克萊降評 UPM 示警新產能壓頂 × Suzano 10 月提漲 20 美元 × 中國工紙包裝微幅提漲 30–50 元 × 日資 1.1 億美元插旗越南同奈擴廠 |
| **010** | 2026-10-02 | [HTML](./Reports/PaperLuz-010_2026-10-02.html) · [PDF](./Reports/PaperLuz-010_2026-10-02.pdf) · [MD](./Reports/PaperLuz-010_2026-10-02.md) | [HTML](./Reports/PaperLuz-010_2026-10-02_EN.html) · [PDF](./Reports/PaperLuz-010_2026-10-02_EN.pdf) · [MD](./Reports/PaperLuz-010_2026-10-02_EN.md) | Smurfit Westrock 4.2 億美元收購智利 CMPC 紙箱事業 × 台灣永豐餘與正隆衛生紙無漲價規劃 × 歐盟 PFHxA 禁令倒數 16 天 × Suzano 10月闊葉漿提漲新波瀾 × 北美 PCA 關閉俄亥俄紙器廠深化整併 × 中國白卡紙提價全面入帳 |
| **009** | 2026-09-25 | [HTML](./Reports/PaperLuz-009_2026-09-25.html) · [PDF](./Reports/PaperLuz-009_2026-09-25.pdf) · [MD](./Reports/PaperLuz-009_2026-09-25.md) | [HTML](./Reports/PaperLuz-009_2026-09-25_EN.html) · [PDF](./Reports/PaperLuz-009_2026-09-25_EN.pdf) · [MD](./Reports/PaperLuz-009_2026-09-25_EN.md) | 玖龍紙業 FY2026 淨利翻倍至 35.8 億元 × 中國白卡三巨頭全額落實每噸提漲 200 元 × 台廠造紙四雄綠色採購破百億 × 華紙台東廠火警無損產線 × 歐盟 PFHxA 禁令倒數 23 天 |
| **008** | 2026-09-18 | [HTML](./Reports/PaperLuz-008_2026-09-18.html) · [PDF](./Reports/PaperLuz-008_2026-09-18.pdf) · [MD](./Reports/PaperLuz-008_2026-09-18.md) | [HTML](./Reports/PaperLuz-008_2026-09-18_EN.html) · [PDF](./Reports/PaperLuz-008_2026-09-18_EN.pdf) · [MD](./Reports/PaperLuz-008_2026-09-18_EN.md) | 【特別專欄】全球與台灣食品包裝產業洞察（紙袋 · 紙杯 · 紙模塑 · 折疊盒）× 中國紙廠雙節停機保價 × CMPC 3.7 億美元簽約巴西專用深水碼頭 × 北美工紙 Raw Spread $840 歷史極限點 × 歐盟 PFHxA 禁令倒數 30 天 |
| **007** | 2026-09-11 | [HTML](./Reports/PaperLuz-007_2026-09-11.html) · [PDF](./Reports/PaperLuz-007_2026-09-11.pdf) · [MD](./Reports/PaperLuz-007_2026-09-11.md) | [HTML](./Reports/PaperLuz-007_2026-09-11_EN.html) · [PDF](./Reports/PaperLuz-007_2026-09-11_EN.pdf) · [MD](./Reports/PaperLuz-007_2026-09-11_EN.md) | 台廠 8 月營收報捷（正隆創 20 個月新高）× 南美木漿港口物流深水戰略（CMPC 獲批 3 億美元專用碼頭）× APP 印尼 H1 獲利翻倍 127% × 中國雙節前停機保價 |
| **006** | 2026-09-04 | [HTML](./Reports/PaperLuz-006_2026-09-04.html) · [PDF](./Reports/PaperLuz-006_2026-09-04.pdf) · [MD](./Reports/PaperLuz-006_2026-09-04.md) | [HTML](./Reports/PaperLuz-006_2026-09-04_EN.html) · [PDF](./Reports/PaperLuz-006_2026-09-04_EN.pdf) · [MD](./Reports/PaperLuz-006_2026-09-04_EN.md) | 北美工紙 9/1 調價全面生效落袋 × Suzano 領銜亞洲漿價調升 $20 × 中國 GB 4806.10 塗層新規施行 × 正隆 H1 獲利暴增 52 倍 |
| **005** | 2026-08-28 | [HTML](./Reports/PaperLuz-005_2026-08-28.html) · [PDF](./Reports/PaperLuz-005_2026-08-28.pdf) · [MD](./Reports/PaperLuz-005_2026-08-28.md) | [HTML](./Reports/PaperLuz-005_2026-08-28_EN.html) · [PDF](./Reports/PaperLuz-005_2026-08-28_EN.pdf) · [MD](./Reports/PaperLuz-005_2026-08-28_EN.md) | 北美工紙 9/1 調價倒數 3 天 × 原油破 $94 美元與海運 BSS 附加費 × 亞洲木漿備貨啟動 |
| **004** | 2026-08-21 | [HTML](./Reports/PaperLuz-004_2026-08-21.html) · [PDF](./Reports/PaperLuz-004_2026-08-21.pdf) · [MD](./Reports/PaperLuz-004_2026-08-21.md) | [HTML](./Reports/PaperLuz-004_2026-08-21_EN.html) · [PDF](./Reports/PaperLuz-004_2026-08-21_EN.pdf) · [MD](./Reports/PaperLuz-004_2026-08-21_EN.md) | 榮成分割轉型控股 × 北美工紙 9/1 調價倒數 × 歐盟 PPWR 正式生效與 PFAS 嚴格管制 |
| **003** | 2026-08-14 | [HTML](./Reports/PaperLuz-003_2026-08-14.html) · [PDF](./Reports/PaperLuz-003_2026-08-14.pdf) · [MD](./Reports/PaperLuz-003_2026-08-14.md) | [HTML](./Reports/PaperLuz-003_2026-08-14_EN.html) · [PDF](./Reports/PaperLuz-003_2026-08-14_EN.pdf) · [MD](./Reports/PaperLuz-003_2026-08-14_EN.md) | 船運費與能源連動評估 × 全鏈預測矩陣 × 歐盟 PPWR 強制生效 |
| **002** | 2026-08-07 | [HTML](./Reports/PaperLuz-002_2026-08-07.html) · [PDF](./Reports/PaperLuz-002_2026-08-07.pdf) · [MD](./Reports/PaperLuz-002_2026-08-07.md) | [HTML](./Reports/PaperLuz-002_2026-08-07_EN.html) · [PDF](./Reports/PaperLuz-002_2026-08-07_EN.pdf) · [MD](./Reports/PaperLuz-002_2026-08-07_EN.md) | 歐盟 PPWR 倒數五天 × PFAS 全面禁用 × 2026 紙包裝五大趨勢 |
| **001** | 2026-07-31 | [HTML](./Reports/PaperLuz-001_2026-07-31.html) · [PDF](./Reports/PaperLuz-001_2026-07-31.pdf) · [MD](./Reports/PaperLuz-001_2026-07-31.md) | [HTML](./Reports/PaperLuz-001_2026-07-31_EN.html) · [PDF](./Reports/PaperLuz-001_2026-07-31_EN.pdf) · [MD](./Reports/PaperLuz-001_2026-07-31_EN.md) | 北美箱板紙供給收縮 × 亞洲漿價底部盤整 × 歐盟包裝法規倒數 |

---

## 🛠️ 本地開發與預覽 (Local Preview)

您可以在本地使用任何靜態網頁伺服器（例如 Python 內建 HTTP Server）預覽網站：

```bash
# 在專案根目錄啟動伺服器
python -m http.server 8000

# 瀏覽器開啟：
# 中文版：http://localhost:8000
# 英文版：http://localhost:8000/EN/
```

### 產出 A4 PDF 交付檔

```bash
# 轉換全部報告至 A4 PDF
python convert_pdf.py --all

# 或轉換指定期數
python convert_pdf.py Reports/PaperLuz-004_2026-08-21.html
```

### 📬 每週雙語電子報自動派送 (Automated Weekly Newsletter)

Paperluz 支援將最新發布之產業情報自動寄送至訂閱者信箱（分流中文與英文雙名冊）：

```bash
# 本地 Dry-Run 模擬生成 HTML 預覽與檢查派送名冊 (不發送郵件)
python Reports/send_newsletter.py --issue 019 --dry-run

# 單一信箱測試寄送
python Reports/send_newsletter.py --issue 019 --test-email user@example.com --lang zh

# 檢視目前資料庫訂閱者名冊
python Reports/data/manage_db.py list-subscribers

# 登記新訂閱者
python Reports/data/manage_db.py add-subscriber --email user@example.com --lang zh --company "正隆"
```

- **定時自動出刊**：已內建 [`.github/workflows/weekly_newsletter.yml`](./.github/workflows/weekly_newsletter.yml)，每週五上午 07:00 (UTC+8) 自動執行出刊發信管線。
- **發信服務憑證**：於 GitHub 倉庫 `Settings -> Secrets -> Actions` 配置 `SMTP_SERVER`、`SMTP_PORT`、`SMTP_USERNAME`、`SMTP_PASSWORD` 與 `SENDER_EMAIL` 即可無縫啟用。

---

## 🌐 GitHub Pages 部署設定說明 (Deployment Setup)

本專案已完全相容於 GitHub Pages：
1. **GitHub Actions 模式 (推薦)**：已內建 [`.github/workflows/deploy.yml`](./.github/workflows/deploy.yml)，在 GitHub 倉庫設定 `Settings -> Pages -> Build and deployment -> Source` 選擇 **GitHub Actions** 即可自動部署。
2. **Branch 模式**：亦可直接選擇 `Deploy from a branch` 並指定 `master` (或 `main`) 分支的 `/ (root)` 目錄。

---

*© 2026 光網資訊 Luznet ∕ Paperluz 產業情報. All rights reserved.*
