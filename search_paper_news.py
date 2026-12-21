#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Paperluz Intelligence Engine v8.0 (Comprehensive Regulatory Radar, Direct Industry RSS, Zero-Spam Gate & Executive Synthesis Edition)
======================================================================================================================================
核心升級特點 (v8.0)：
  1. 42+ 精準高訊噪比情報源 (17 大區域與主題專軌)：
     - 新增「⚖️ 全球與台灣法規/碳費/關稅專軌」（EU EUDR / PPWR / CBAM / Waste Shipment / PFHxA、US EPR / FDA PFAS、台灣碳費/環境部減塑、中國 GB 4806/雙碳政策）。
     - 新增「💹 木漿、期貨、廢紙與箱板紙報價專軌」（生意社、紙漿與瓦楞原紙期貨、Fastmarkets/EUWID/PULPAPERnews/Lesprom）。
     - 新增「🚢 能源、煤炭與海運物流專軌」（Brent/WTI、秦皇島動力煤、BDI、SCFI、南美木片鐵路與深水港物流）。
     - 新增「📰 權威紙業垂直媒體直連通道」（Packaging Dive、Wood Central 原生 RSS 及 Packaging Europe / EUWID / PULPAPERnews / Lesprom / Resource Recycling / Recycling Today 專軌）。
  2. 零汙染反噪音閘門 (Zero-Spam Anti-Noise Gate v8.0)：
     - 徹底攔截 SEO 付費假研報 (Market Forecast to Grow / Profiling X Key Players / Fortune Business Insights / Maximize Market Research)、量化機器人股評、券商評級快訊、無關證券集體訴訟與生活娛樂軟文。
     - 導入「實體加分上限 (Entity Cap ≤ 2)」，防止堆砌公司名稱之新聞洗分佔據 Top Signals。
  3. 確定性日期區間與週報切分支援 (`--since` / `--until` / `--out-date` / `--no-portal`)：
     - 支援按每週五出刊週期（週六～週五）精準回溯、切分並歸檔歷史與當週快照，同時自動更新 SQLite `paperluz.db` 與 `latest_intelligence.json`。
  4. 多維度自動總結與法規雷達專報 (Executive Synthesis & Regulatory Radar)：
     - 自動產出六大產業維度執行摘要、法規標籤矩陣 (`EUDR` / `PPWR` / `Waste Shipment` / `CBAM` / `PFAS` / `台灣碳費` / `US EPR` / `貿易關稅`) 與量化數據快查表。
"""

import sys
import os
import re
import html
import hashlib
import argparse
import urllib.request
import json
import sqlite3
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone, timedelta
from concurrent.futures import ThreadPoolExecutor, as_completed

# Windows 終端機預設 cp950 無法顯示 Unicode 符號，強制切換為 UTF-8
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SNAPSHOT_DIR = os.path.join(SCRIPT_DIR, "Reports", "data", "news_snapshots")
DB_PATH = os.path.join(SCRIPT_DIR, "Reports", "data", "paperluz.db")

ENGINE_VERSION = "Paperluz Engine v8.0 (Comprehensive Regulatory Radar, Direct Industry RSS & Executive Synthesis Edition)"

# ═════════════════════════════════════════════════════════════════════════
# 1. 全球、法規、報價與垂直媒體情報來源註冊表 (17 大板塊 · 42+ Feed 源)
# ═════════════════════════════════════════════════════════════════════════

REGIONAL_FEEDS = {
    "⚖️ 全球紙業法規、禁塑、碳費與貿易關稅 (Global Regulations: EUDR / PPWR / CBAM / EPR / 台灣碳費)": {
        "Google News (EU EUDR / PPWR / CBAM / Waste Shipment)": "https://news.google.com/rss/search?q=(EUDR+OR+PPWR+OR+PFHxA+OR+%22recovered+paper+exports%22+OR+%22end-of-waste%22)+(packaging+OR+pulp+OR+paper+OR+forestry)+when:14d&hl=en-US&gl=US&ceid=US:en",
        "Google News (US EPR SB 54 / FDA PFAS / Paper Tariffs)": "https://news.google.com/rss/search?q=(%22packaging+EPR%22+OR+%22SB+54%22+OR+%22PFAS-free+packaging%22+OR+%22paper+tariff%22+OR+%22antidumping%22)+(paper+OR+pulp+OR+packaging+OR+containerboard)+when:14d&hl=en-US&gl=US&ceid=US:en",
        "Google News (台灣碳費 環境部減塑 資源循環 紙容器法規)": "https://news.google.com/rss/search?q=(%E7%A2%B3%E8%B2%BB+OR+%E6%B8%9B%E5%A1%91+OR+%E8%B3%87%E6%BA%90%E5%BE%AA%E7%92%B0+OR+%E7%B4%99%E5%AE%B9%E5%99%A8%E5%9B%9E%E6%94%B6+OR+EUDR)+(%E9%80%A0%E7%B4%99+OR+%E7%B4%99%E6%A5%AD+OR+%E5%8C%85%E8%A3%9D+OR+%E6%AD%A3%E9%9A%86+OR+%E6%B0%B8%E8%B1%90%E9%A4%98+OR+%E8%8F%AF%E7%B4%99+OR+%E6%A6%AE%E6%88%90)+when:14d&hl=zh-TW&gl=TW&ceid=TW:zh-Hant",
        "Google News (中國 GB 4806 / 環保限塑 / 雙碳造紙政策)": "https://news.google.com/rss/search?q=(%22GB+4806%22+OR+%E9%99%90%E5%A1%91+OR+%E5%8F%8C%E7%A2%B3+OR+%E5%8F%8D%E5%80%BE%E9%94%80+OR+%E7%8E%AF%E4%BF%9D%E6%94%BF%E7%AD%96)+(%E9%80%A0%E7%BA%B8+OR+%E7%BA%B8%E5%8C%85%E8%A3%85+OR+%E7%99%BD%E5%8D%A1%E7%BA%B8+OR+%E7%BA%B8%E6%B5%86)+when:14d&hl=zh-CN&gl=CN&ceid=CN:zh-Hans",
    },
    "📰 權威紙業垂直媒體直連通道 (Direct Tier-1 Pulp, Paper & Packaging Media)": {
        "Packaging Dive (Direct RSS)": "https://www.packagingdive.com/feeds/news/",
        "Wood Central (Direct RSS)": "https://woodcentral.com.au/feed/",
        "Google News (PULPAPERnews / EUWID / Lesprom)": "https://news.google.com/rss/search?q=(site:pulpapernews.com+OR+site:euwid-paper.com+OR+site:lesprom.com)+when:14d&hl=en-US&gl=US&ceid=US:en",
        "Google News (Packaging Europe / Packaging Insights)": "https://news.google.com/rss/search?q=(site:packagingeurope.com+OR+site:packaginginsights.com)+(paper+OR+fiber+OR+fibre+OR+pulp+OR+PPWR+OR+carton+OR+molded)+when:14d&hl=en-US&gl=US&ceid=US:en",
        "Google News (Resource Recycling / Recycling Today Fiber)": "https://news.google.com/rss/search?q=(site:resource-recycling.com+OR+site:recyclingtoday.com)+(paper+OR+OCC+OR+containerboard+OR+corrugated+OR+fiber+OR+mill)+when:14d&hl=en-US&gl=US&ceid=US:en",
    },
    "💹 全球木漿、期貨、廢紙與箱板紙報價動態 (Pulp / Futures / OCC / Paperboard Pricing)": {
        "Google News (中國紙漿期貨 瓦楞原紙期貨 國廢 漲價函)": "https://news.google.com/rss/search?q=(%E7%BA%B8%E6%B5%86%E6%9C%9F%E8%B4%A7+OR+%E7%93%A6%E6%A5%9E%E5%8E%9F%E7%BA%B8%E6%9C%9F%E8%B4%A7+OR+%E9%92%88%E5%8F%B6%E6%B5%86+OR+%E9%98%94%E5%8F%B6%E6%B5%86+OR+%E5%BA%9F%E9%BB%84%E6%9D%BF%E7%BA%B8+OR+%E6%B6%A8%E4%BB%B7%E5%87%BD)+(%E9%80%A0%E7%BA%B8+OR+%E7%BA%B8%E4%B8%9A+OR+%E4%B8%8A%E6%9C%9F%E6%89%80+OR+%E7%94%9F%E6%84%8F%E7%A4%BE)+when:14d&hl=zh-CN&gl=CN&ceid=CN:zh-Hans",
        "Google News (Global Pulp NBSK/BHKP/OCC Price & Fastmarkets)": "https://news.google.com/rss/search?q=(Fastmarkets+OR+RISI+OR+NBSK+OR+BHKP+OR+%22pulp+prices%22+OR+%22containerboard+price%22+OR+%22OCC+prices%22)+(pulp+OR+paper+OR+packaging)+when:14d&hl=en-US&gl=US&ceid=US:en",
    },
    "🚢 能源、煤炭與海運物流雷達 (Energy, Coal, SCFI, BDI & Forestry Logistics)": {
        "Google News (BDI / SCFI / Pulp & Forestry Rail/Port Logistics)": "https://news.google.com/rss/search?q=(%22Baltic+Dry+Index%22+OR+SCFI+OR+%22freight+rates%22+OR+%22pulp+mill%22+railway+OR+%22wood+chips%22+port)+(shipping+OR+pulp+OR+container+OR+bulk)+when:14d&hl=en-US&gl=US&ceid=US:en",
        "Google News (秦皇島動力煤 BDI SCFI 運價 能源成本)": "https://news.google.com/rss/search?q=(%E7%A7%A6%E7%9A%87%E5%B2%9B%E5%8A%A8%E5%8A%9B%E7%85%A4+OR+%22CCI+5500%22+OR+%E6%B3%A2%E7%BD%97%E7%9A%84%E6%B5%B7%E5%B9%B2%E6%95%A3%E8%B4%A7+OR+%22SCFI%22%E8%BF%90%E4%BB%B7)+when:14d&hl=zh-CN&gl=CN&ceid=CN:zh-Hans",
    },
    "🇺🇸 北美造紙與包裝巨頭 (US Paper & Packaging: IP / Smurfit Westrock / PCA / DS Smith)": {
        "Google News (US Containerboard & Packaging Majors)": "https://news.google.com/rss/search?q=containerboard+OR+kraftliner+OR+%22International+Paper%22+OR+%22Smurfit+Westrock%22+OR+%22Packaging+Corp%22+OR+%22DS+Smith%22+OR+Sylvamo+when:14d&hl=en-US&gl=US&ceid=US:en",
        "Yahoo Finance (International Paper - IP)": "https://finance.yahoo.com/rss/headline?s=IP",
        "Yahoo Finance (Smurfit Westrock - SW)": "https://finance.yahoo.com/rss/headline?s=SW",
        "Yahoo Finance (Packaging Corp of America - PKG)": "https://finance.yahoo.com/rss/headline?s=PKG",
    },
    "🇺🇸 北美食品包裝與速食連鎖紙袋容器 (US Food Packaging: Paper Bags / Cups / Molded Fiber)": {
        "Google News (US Food Packaging & Molded Fiber)": "https://news.google.com/rss/search?q=(%22paper+bag%22+OR+%22paper+cup%22+OR+%22molded+fiber%22+OR+%22PFAS-free%22)+(packaging+OR+paperboard)+when:14d&hl=en-US&gl=US&ceid=US:en",
        "Google News (US Packaging Giants: Graphic Packaging / Novolex / Huhtamaki / Karat)": "https://news.google.com/rss/search?q=(%22Graphic+Packaging%22+OR+%22Novolex%22+OR+%22Huhtamaki%22+OR+%22Pactiv+Evergreen%22+OR+%22Karat+Packaging%22)+when:14d&hl=en-US&gl=US&ceid=US:en",
    },
    "🇪🇺 歐洲紙業與生物材料龍頭 (Europe Leaders: UPM / Stora Enso / Mondi / DS Smith / Metsä)": {
        "Google News (Europe Pulp & Packaging: UPM / Stora Enso / Mondi / Billerud / DS Smith)": "https://news.google.com/rss/search?q=UPM-Kymmene+OR+%22Stora+Enso%22+OR+%22Mondi+Group%22+OR+%22Metsa+Board%22+OR+Billerud+OR+%22Bergslagets+Skogar%22+when:14d&hl=en-US&gl=US&ceid=US:en",
        "Yahoo Finance (UPM-Kymmene - UPMKY)": "https://finance.yahoo.com/rss/headline?s=UPMKY",
        "Yahoo Finance (Stora Enso - SEOAY)": "https://finance.yahoo.com/rss/headline?s=SEOAY",
    },
    "🇨🇱/🇧🇷 南美主要漿廠 (South America Pulp Giants: Suzano / Arauco / CMPC / Eldorado / Klabin)": {
        "Google News (Suzano / Arauco / CMPC / Eldorado / Klabin Pulp)": "https://news.google.com/rss/search?q=(%22Arauco%22+OR+%22CMPC%22+OR+%22Suzano%22+OR+%22Eldorado+Brasil%22+OR+Klabin)+pulp+when:14d&hl=en-US&gl=US&ceid=US:en",
        "Yahoo Finance (Suzano - SUZ)": "https://finance.yahoo.com/rss/headline?s=SUZ",
        "Yahoo Finance (Empresas CMPC - CMPC.SN)": "https://finance.yahoo.com/rss/headline?s=CMPC.SN",
        "Yahoo Finance (Empresas Copec / Arauco - COPEC.SN)": "https://finance.yahoo.com/rss/headline?s=COPEC.SN",
    },
    "🪵 全球木片、廢紙與纖維原料鏈 (Woodchips, OCC & Global Fiber)": {
        "Google News (Global Woodchips, Pulpwood & Recovered Paper)": "https://news.google.com/rss/search?q=(%22wood+chips%22+OR+woodchips+OR+pulpwood+OR+%22recovered+paper%22+OR+NBSK+OR+BHKP)+(pulp+OR+paper+OR+mill+OR+export)+when:14d&hl=en-US&gl=US&ceid=US:en",
        "Google News (亞洲木片 紙漿 長纖 短纖 美廢 OCC)": "https://news.google.com/rss/search?q=(%E6%9C%A8%E7%89%87+OR+%E9%97%8A%E8%91%89%E6%BC%BF+OR+%E9%87%9D%E8%91%89%E6%BC%BF+OR+%E7%B4%99%E6%BC%BF+OR+%E5%BB%A2%E7%B4%99)+(%E9%80%A0%E7%B4%99+OR+%E6%BC%BF%E5%BB%A0+OR+%E5%A0%B1%E5%83%B9+OR+%E5%BA%AB%E5%AD%98)+when:14d&hl=zh-TW&gl=TW&ceid=TW:zh-Hant",
    },
    "🇯🇵 日本市場三大龍頭 (Japan Big 3: Oji / Daio / Nippon Paper / Hokuetsu)": {
        "Google News (日本紙業: 王子 大王 日本製紙 北越)": "https://news.google.com/rss/search?q=%E7%8E%8B%E5%AD%90%E3%83%9B%E3%83%BC%E3%83%AB%E3%83%87%E3%82%A3%E3%83%B3%E3%82%B0%E3%82%B9+OR+%E5%A4%A7%E7%8E%8B%E8%A3%BD%E7%B4%99+OR+%E6%97%A5%E6%9C%AC%E8%A3%BD%E7%B4%99+OR+%E5%8C%97%E8%B6%8A%E3%82%B3%E3%83%BC%E3%83%9D%E3%83%AC%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3+when:14d&hl=ja&gl=JP&ceid=JP:ja",
        "Yahoo Finance JP (王子ホールディングス - 3861.T)": "https://finance.yahoo.com/rss/headline?s=3861.T",
        "Yahoo Finance JP (大王製紙 - 3880.T)": "https://finance.yahoo.com/rss/headline?s=3880.T",
        "Yahoo Finance JP (日本製紙 - 3863.T)": "https://finance.yahoo.com/rss/headline?s=3863.T",
    },
    "🇯🇵 日本高階紙袋與脫塑食品容器 (Japan Sustainable Food Packaging & Paper Bags)": {
        "Google News (日本脫塑食品容器與紙製包材)": "https://news.google.com/rss/search?q=(%E7%B4%99%E8%A2%8B+OR+%E7%B4%99%E5%AE%B9%E5%99%A8+OR+%E3%83%91%E3%83%AB%E3%83%97%E3%83%A2%E3%83%BC%E3%83%AB%E3%83%89+OR+%E7%B4%99%E3%83%91%E3%83%83%E3%82%AF)+(%E8%84%B1%E3%83%97%E3%83%A9+OR+%E5%8C%85%E8%A3%85+OR+%E8%80%90%E6%B2%B9+OR+%E3%83%90%E3%83%AA%E3%82%A2)+when:14d&hl=ja&gl=JP&ceid=JP:ja",
        "Google News (日本包裝袋企業: ザ・パック シモジマ SHIELDPLUS)": "https://news.google.com/rss/search?q=(%22%E3%82%B6%E3%83%BB%E3%83%91%E3%83%83%E3%82%AF%22+OR+%E3%82%B7%E3%83%A2%E3%82%B8%E3%83%9E+OR+SHIELDPLUS)+(%E5%8C%85%E8%A3%85+OR+%E7%B4%99+OR+%E3%83%91%E3%83%83%E3%82%B1%E3%83%BC%E3%82%B8)+when:14d&hl=ja&gl=JP&ceid=JP:ja",
    },
    "🇨🇳 中國工紙、APP 金光 ∕ 博匯紙業 & 大宗白卡": {
        "Google News (中國紙業: 玖龍 理文 山鷹 太陽 博匯 晨鳴 五洲特紙)": "https://news.google.com/rss/search?q=%E7%8E%96%E9%BE%99%E7%BA%B8%E4%B8%9A+OR+%E7%90%86%E6%96%87%E9%80%A0%E7%BA%B8+OR+%E5%B1%B1%E9%B9%B0%E5%9B%BD%E9%99%85+OR+%E5%8D%9A%E6%B1%87%E7%BA%B8%E4%B8%9A+OR+%E5%A4%AA%E9%98%B3%E7%BA%B8%E4%B8%9A+OR+%E4%BA%94%E6%B4%B2%E7%89%B9%E7%BA%B8+OR+%E7%99%BD%E5%8D%A1%E7%BA%B8+OR+%E7%93%A6%E6%A5%9E%E7%BA%B8+when:14d&hl=zh-CN&gl=CN&ceid=CN:zh-Hans",
        "Yahoo Finance CN (博匯紙業 - 600966.SS)": "https://finance.yahoo.com/rss/headline?s=600966.SS",
    },
    "🇨🇳 中國餐飲包裝與紙模塑出海 (China Food Contact & Molded Fiber: 白卡/紙杯/外賣紙袋)": {
        "Google News (中國紙模塑與植纖餐盒)": "https://news.google.com/rss/search?q=(%E7%BA%B8%E6%A8%A1%E5%A1%91+OR+%E6%A4%8D%E7%BA%A4%E9%A4%90%E7%9B%92+OR+%E7%BA%B8%E6%B5%86%E6%A8%A1%E5%A1%91+OR+%E4%BC%97%E9%91%AB%E8%82%A1%E4%BB%BD+OR+%E8%A3%95%E5%90%8C%E7%A7%91%E6%8A%80)+when:14d&hl=zh-CN&gl=CN&ceid=CN:zh-Hans",
        "Google News (中國食品包裝紙與紙容器企業)": "https://news.google.com/rss/search?q=(%E9%A3%9F%E5%93%81%E5%8C%85%E8%A3%85%E7%BA%B8+OR+%E9%A3%9F%E5%93%81%E5%8D%A1%E7%BA%B8+OR+%E6%97%A0%E6%B0%9F%E9%98%B2%E6%B2%B9%E7%BA%B8+OR+%E6%B0%B4%E6%80%A7%E6%B6%82%E5%B1%82+%E7%BA%B8%E6%9D%AF)+when:14d&hl=zh-CN&gl=CN&ceid=CN:zh-Hans",
    },
    "🇦🇺/🇳🇿 澳洲與紐西蘭包裝轉型與植纖紙袋 (ANZ Packaging: APCO / Plastic Bans / Molded Pulp)": {
        "Google News (ANZ Packaging: Paper Bags & Molded Pulp)": "https://news.google.com/rss/search?q=(Australia+OR+%22New+Zealand%22)+(%22paper+bag%22+OR+%22molded+fiber%22+OR+%22moulded+pulp%22+OR+%22paper+packaging%22)+when:14d&hl=en-AU&gl=AU&ceid=AU:en",
        "Google News (ANZ Sustainable Packaging Regulations: APCO)": "https://news.google.com/rss/search?q=(APCO+OR+%22single-use+plastic%22)+(%22paper+packaging%22+OR+packaging+OR+recyclable)+when:14d&hl=en-NZ&gl=NZ&ceid=NZ:en",
    },
    "🇮🇩/🇸🇬/🌏 東南亞主要漿廠與食品容器 (Southeast Asia Pulp & Food Packaging: APP / APRIL / SCGP)": {
        "Google News (Southeast Asia Pulp: APP / APRIL / Indah Kiat / PT RAPP)": "https://news.google.com/rss/search?q=(%22Asia+Pulp+Paper%22+OR+%22Indah+Kiat%22+OR+%22Riau+Andalan%22+OR+%22APRIL+Group%22+OR+%22PT+RAPP%22+OR+Indonesia+pulp)+when:14d&hl=en-US&gl=US&ceid=US:en",
        "Google News (Southeast Asia Food Packaging & Converting: SCG Packaging / Foopak)": "https://news.google.com/rss/search?q=(%22SCG+Packaging%22+OR+SCGP+OR+Foopak+OR+%22containerboard%22)+(Vietnam+OR+Indonesia+OR+Thailand)+when:14d&hl=en-US&gl=US&ceid=US:en",
        "Yahoo Finance ID (PT Indah Kiat Pulp & Paper - INKP.JK)": "https://finance.yahoo.com/rss/headline?s=INKP.JK",
    },
    "🇹🇼 台灣造紙四大廠 (Taiwan Paper: 正隆 榮成 永豐餘 華紙)": {
        "Google News (台灣紙業: 正隆 榮成 永豐餘 華紙 營收/綠電/產能)": "https://news.google.com/rss/search?q=(%E6%AD%A3%E9%9A%86+OR+%E6%A6%AE%E6%88%90+OR+%E6%B0%B8%E8%B1%90%E9%A4%98+OR+%E8%8F%AF%E7%B4%99)+(%E9%80%A0%E7%B4%99+OR+%E5%B7%A5%E7%B4%99+OR+%E7%B4%99%E6%BC%BF+OR+%E7%87%9F%E6%94%B6+OR+%E6%B2%BC%E6%B0%A3+OR+%E5%BA%AB%E8%97%8F%E8%82%A1)+when:14d&hl=zh-TW&gl=TW&ceid=TW:zh-Hant",
    },
    "🇹🇼 台灣食品包裝與容器 (Taiwan Food Packaging: 紙袋/紙杯/紙模塑/紙盒/非塑容器)": {
        "Google News (台灣紙容器 紙餐盒 紙杯 減塑)": "https://news.google.com/rss/search?q=(%E7%B4%99%E5%AE%B9%E5%99%A8+OR+%E7%B4%99%E9%A4%90%E7%9B%92+OR+%E6%A4%8D%E7%BA%96%E9%A4%90%E7%9B%92+OR+%E9%98%B2%E6%B2%B9%E7%B4%99)+(%E6%B8%9B%E5%A1%91+OR+%E5%8C%85%E8%A3%9D+OR+%E7%84%A1%E6%B0%9F+OR+%E9%A3%9F%E5%AE%89)+when:14d&hl=zh-TW&gl=TW&ceid=TW:zh-Hant",
        "Google News (華紙 益利疊 非塑食安 正隆 食品包裝)": "https://news.google.com/rss/search?q=(%E7%9B%8A%E5%88%A9%E7%96%8A+OR+%E9%9D%9E%E5%A1%91%E9%A3%9F%E5%AE%89+OR+%E6%B0%B4%E6%80%A7%E5%A1%97%E5%B1%A4+OR+%E7%B4%99%E5%99%A8%E5%BB%A0+OR+%E7%B4%99%E7%B4%97)+when:14d&hl=zh-TW&gl=TW&ceid=TW:zh-Hant",
    }
}

# ═════════════════════════════════════════════════════════════════════════
# 2. NLP 實體識別、法規標籤、情報源權威分級、反噪音閘門與評分規則
# ═════════════════════════════════════════════════════════════════════════

ENTITY_MAP = {
    "International Paper": "🏢 International Paper",
    "Smurfit Westrock": "🏢 Smurfit Westrock",
    "Smurfit WestRock": "🏢 Smurfit Westrock",
    "Packaging Corp": "🏢 PCA",
    "Packaging Corporation": "🏢 PCA",
    "Graphic Packaging": "🏢 Graphic Packaging",
    "Novolex": "🏢 Novolex (包裝紙袋巨頭)",
    "Pactiv Evergreen": "🏢 Novolex / Pactiv",
    "Huhtamaki": "🏢 Huhtamaki (普樂包裝)",
    "Dart Container": "🏢 Dart Container",
    "New-Indy": "🏢 New-Indy Containerboard",
    "Detmold": "🏢 Detmold Group (澳洲包裝)",
    "SCG Packaging": "🏢 SCG Packaging (泰國)",
    "SCGP": "🏢 SCG Packaging (泰國)",
    "UPM": "🏢 UPM-Kymmene",
    "WISA": "🏢 UPM WISA",
    "Stora Enso": "🏢 Stora Enso",
    "Bergslagets Skogar": "🏢 Bergslagets Skogar (Stora Enso林地)",
    "Mondi": "🏢 Mondi Group",
    "Sappi": "🏢 Sappi",
    "Arauco": "🏢 Arauco Chile",
    "CMPC": "🏢 CMPC",
    "Suzano": "🏢 Suzano",
    "Eldorado": "🏢 Eldorado Brasil",
    "Bracell": "🏢 Bracell (巴西漿廠)",
    "王子": "🏢 王子控股 (Oji)",
    "Oji": "🏢 王子控股 (Oji)",
    "大王": "🏢 大王製紙 (Daio)",
    "Daio": "🏢 大王製紙 (Daio)",
    "日本製紙": "🏢 日本製紙 (NPI)",
    "Nippon Paper": "🏢 日本製紙 (NPI)",
    "北越": "🏢 北越 (Hokuetsu)",
    "ザ・パック": "🏢 The Pack (日本紙袋龍頭)",
    "The Pack": "🏢 The Pack (日本紙袋龍頭)",
    "シモジマ": "🏢 Shimojima (下島包裝)",
    "Shimojima": "🏢 Shimojima (下島包裝)",
    "スーパーバッグ": "🏢 Super Bag (日本包裝袋)",
    "博匯": "🏢 博匯紙業 (APP)",
    "博汇": "🏢 博匯紙業 (APP)",
    "金光": "🏢 金光紙業 (APP)",
    "Asia Pulp": "🏢 APP 金光集團",
    "Foopak": "🏢 APP Foopak (無塑包裝)",
    "Indah Kiat": "🏢 Indah Kiat (APP)",
    "Riau Andalan": "🏢 APRIL / 廖內漿紙",
    "APRIL": "🏢 APRIL / 廖內漿紙",
    "PT RAPP": "🏢 APRIL / PT RAPP",
    "玖龍": "🏢 玖龍紙業 (Nine Dragons)",
    "玖龙": "🏢 玖龍紙業 (Nine Dragons)",
    "Nine Dragons": "🏢 玖龍紙業 (Nine Dragons)",
    "理文": "🏢 理文造紙 (Lee & Man)",
    "Lee & Man": "🏢 理文造紙 (Lee & Man)",
    "山鷹": "🏢 山鷹國際 (Shanying)",
    "山鹰": "🏢 山鷹國際 (Shanying)",
    "Shanying": "🏢 山鷹國際 (Shanying)",
    "太陽紙業": "🏢 太陽紙業 (Sun Paper)",
    "太阳纸业": "🏢 太陽紙業 (Sun Paper)",
    "Sun Paper": "🏢 太陽紙業 (Sun Paper)",
    "五洲特紙": "🏢 五洲特紙 (Wuzhou)",
    "五洲特纸": "🏢 五洲特紙 (Wuzhou)",
    "仙鶴": "🏢 仙鶴股份 (Xianhe)",
    "仙鹤": "🏢 仙鶴股份 (Xianhe)",
    "晨鳴": "🏢 晨鳴紙業 (Chenming)",
    "晨鸣": "🏢 晨鳴紙業 (Chenming)",
    "Chenming": "🏢 晨鳴紙業 (Chenming)",
    "眾鑫": "🏢 眾鑫股份 (紙模塑龍頭)",
    "众鑫": "🏢 眾鑫股份 (紙模塑龍頭)",
    "韶能": "🏢 韶能股份 (植纖模塑)",
    "裕同": "🏢 裕同科技",
    "美盈森": "🏢 美盈森",
    "家聯": "🏢 家聯科技",
    "家联": "🏢 家聯科技",
    "Sylvamo": "🏢 Sylvamo",
    "Metsä": "🏢 Metsä Board",
    "Metsa": "🏢 Metsä Board",
    "Billerud": "🏢 Billerud",
    "Pratt": "🏢 Pratt Industries",
    "DS Smith": "🏢 DS Smith (SMDS)",
    "SMDS": "🏢 DS Smith (SMDS)",
    "Tetra Pak": "🏢 Tetra Pak (利樂)",
    "テトラパック": "🏢 Tetra Pak (利樂)",
    "Karat Packaging": "🏢 Karat Packaging",
    "Klabin": "🏢 Klabin (巴西)",
    "Mercer": "🏢 Mercer International",
    "Altri": "🏢 Altri (葡萄牙溶解漿)",
    "JK Paper": "🏢 JK Paper (印度)",
    "PAPACKS": "🏢 PAPACKS (模塑)",
    "Blue Ocean Closures": "🏢 Blue Ocean Closures",
    "LEI Packaging": "🏢 LEI Packaging (美模塑)",
    "亞太森博": "🏢 亞太森博 (APRIL)",
    "亚太森博": "🏢 亞太森博 (APRIL)",
    "聯盛漿紙": "🏢 聯盛漿紙",
    "联盛浆纸": "🏢 聯盛漿紙",
    "廣西金桂": "🏢 廣西金桂 (APP)",
    "广西金桂": "🏢 廣西金桂 (APP)",
    "正隆": "🏢 正隆 (1904)",
    "榮成": "🏢 榮成 (1909)",
    "榮成低碳紙箱": "🏢 榮成 (1909)",
    "永豐餘": "🏢 永豐餘 (1907)",
    "華紙": "🏢 華紙 (1905)",
    "中華紙漿": "🏢 華紙 (1905)",
    "益利疊": "🏢 華紙 益利疊 (CircuWell)",
    "CircuWell": "🏢 華紙 益利疊 (CircuWell)",
    "捷比達": "🏢 捷比達 (GPPC)",
    "富利康": "🏢 富利康",
    "永純": "🏢 永純紙業",
    "廣源": "🏢 廣源造紙",
}

TOPIC_KEYWORDS = {
    "價格與調幅": ["price", "pricing", "hike", "漲價", "涨价", "調價", "调价", "提價", "提价", "報價", "报价", "牌價", "per ton", "per tonne", "元/噸", "元/吨", "利差", "spread", "surcharge", "附加費", "凍漲", "期货", "期貨", "交割厂库", "交割廠庫"],
    "產能與營運": ["mill", "capacity", "expansion", "closure", "curtailment", "plant", "facility", "產能", "产能", "擴產", "扩产", "停機", "停机", "歲修", "關廠", "投產", "投产", "開工率", "稼動率", "專案", "project", "nameplate", "操業停止", "生産断念", "代替生産", "動土"],
    "綠色法規與ESG": ["PPWR", "EUDR", "PFAS", "PFHxA", "CBAM", "GB 4806", "EPR", "end-of-waste", "non-OECD", "carbon", "decarbonization", "碳費", "環保", "生質能", "沼氣發電", "沼气发电", "無塑", "无塑", "可回收", "永續", "DDS", "禁令", "ban", "CDP", "single-use packaging", "forestry concessions", "under-invoicing"],
    "食品包裝與容器": ["food packaging", "paper packaging", "food container", "tableware", "dairy lids", "consumer packaging", "食品包裝", "食品包装", "食品容器", "食品包装資材", "餐飲包裝", "外帶包材", "紙容器", "纸容器", "食品級", "食品级"],
    "紙袋與手提包裝": ["paper bag", "kraft bag", "shopping bag", "bakery bag", "SOS bag", "紙袋", "纸袋", "手提袋", "牛皮紙袋", "防油紙袋", "手挽袋"],
    "紙杯與飲品容器": ["paper cup", "hot cup", "cold cup", "beverage cup", "cup sleeve", "aqueous cup", "紙杯", "纸杯", "杯套", "冷熱飲杯", "無塑紙杯", "水性塗層紙杯", "淋膜紙杯"],
    "紙模塑與植纖餐具": ["molded pulp", "molded fiber", "moulded pulp", "bagasse", "plant fiber", "clamshell", "fiber-based", "紙模塑", "纸模塑", "植纖", "植纤", "甘蔗渣", "模塑", "漿模", "浆模", "植纖餐盒", "パルプモールド"],
    "食品紙盒與折疊盒": ["folding carton", "food box", "takeaway container", "meal box", "burger box", "pizza box", "紙盒", "纸盒", "餐盒", "折疊盒", "便當盒", "彩盒", "紙パック"],
    "無塑無氟與阻隔塗層": ["PFAS-free", "plastic-free", "aqueous barrier", "fluorine-free", "bio-barrier", "greaseproof", "water-based coating", "biodegradable coating", "水性阻隔", "水性塗層", "水性涂层", "無氟", "无氟", "防油紙", "防油纸", "去塑", "走塑", "脫プラ", "脱プラ", "無塑淋膜", "可堆肥", "可降解", "可分解塗層", "耐油", "バリア", "外装フィルムを廃止"],
    "包裝禁塑法規與認證": ["single-use plastic", "single-use packaging", "APCO", "ARL", "SB 54", "AB 1200", "BPI", "DIN CERTCO", "FSC", "一次性餐具", "禁塑令", "減塑", "减塑", "資源循環", "包裝協議", "食品接觸安全"],
    "能源與海運物流": ["brent", "wti", "crude", "coal", "原油", "煤炭", "動力煤", "动力煤", "scfi", "bdi", "baltic dry", "freight", "運費", "运价", "運價", "航運", "港口", "terminal", "logistics", "railway", "深水港", "RNG", "沼氣發電", "綠電"],
    "新材料與高階包裝": ["CNF", "nanocellulose", "SHIELDPLUS", "Foopak", "liquid packaging", "液體紙盒", "熱感紙", "阻隔紙", "奈米纖維", "極細木質繊維", "セルロース", "紙紗", "蕉麻", "bio-based net"],
    "大宗木片與原料": ["woodchip", "wood chips", "pulpwood", "eucalyptus", "recovered paper", "recovered fiber", "MRF", "木片", "原木", "廢紙", "废纸", "OCC", "長纖", "短纖", "闊葉漿", "針葉漿", "NBSK", "BHKP", "pulp"],
    "財報與併購": ["earnings", "revenue", "EBITDA", "quarter", "Q1", "Q2", "Q3", "Q4", "results", "acquisition", "merger", "spin-off", "spinoff", "separation", "split", "buyback", "repurchase", "loan", "營收", "营收", "淨利", "净利", "獲利", "財報", "併購", "收購", "分拆", "庫藏股", "回購", "借款", "売上高", "決算", "上方修正"],
    "貿易救濟與關稅": ["dumping", "antidumping", "countervailing", "tariff", "FTA", "trade dispute", "關稅", "关税", "反傾銷", "反倾销", "反補貼", "雙反", "救濟", "自貿協定"]
}

# 法規與政策細分標籤（專用於法規雷達專報）
REGULATORY_PILLARS = {
    "🇪🇺 EU EUDR 零毀林法規": ["eudr", "deforestation", "dds", "零毀林", "零毁林", "林地許可", "forestry concessions", "seized april"],
    "🇪🇺 EU PPWR 包裝與包裝廢棄物法規": ["ppwr", "single-use packaging", "packaging rules", "packaging minimization", "authorized representative", "packaging regulation"],
    "🇪🇺 EU 廢紙出口與循環規範 (WSR / End-of-Waste)": ["non-oecd", "end-of-waste", "recovered paper exports", "copacel", "waste shipment"],
    "🇪🇺 EU CBAM 碳邊境與氣候規範": ["cbam", "碳邊境", "碳关税", "碳關稅"],
    "🧪 全球 PFAS / PFHxA 無氟禁令": ["pfas", "pfhxa", "無氟", "无氟", "fluorine-free"],
    "🇹🇼 台灣碳費、減塑與資源循環": ["碳費", "環境部", "減塑", "資源循環", "沼氣發電", "廚餘轉綠電", "紙容器回收"],
    "🇺🇸 美國 EPR (SB 54) 與 FDA 包裝法規": ["sb 54", "ab 1200", "packaging epr", "epr ", "fda"],
    "🇦🇺/🇳🇿 紐澳 APCO 與減塑認證": ["apco", "arl", "check locally"],
    "🇨🇳 中國 GB 4806 / 雙碳與期貨監管": ["gb 4806", "双碳", "雙碳", "瓦楞原纸期货", "瓦楞原紙期貨", "交割厂库"],
    "🌐 國際貿易關稅、FTA 與反傾銷": ["tariff", "antidumping", "fta", "關稅", "关税", "反傾銷", "反倾销", "under-invoicing"],
}

# 負向噪音黑名單 v8.0 (全面攔截 SEO 假研報、機器人股評、卡牌/高爾夫/娛樂軟文、非紙業新聞)
NEGATIVE_PATTERNS = [
    # 1. SEO 付費假研報與預測垃圾文
    r"Market Forecast to Grow from .* by 20\d\d",
    r"Industry Revenue Forecast to Reach .* by 20\d\d",
    r"Market Report 20\d\d:\s*Size,?\s*Trends",
    r"Trends and Strategic Growth Outlook 20\d\d-20\d\d",
    r"Profiling .* &\s*\d*\s*Other Key Players",
    r"Market Size,?\s*Share\s*(?:\||,)\s*(?:Trends|Forecast)",
    r"Market To 203\d.*IndexBox",
    r"Market in the Middle East:\s*Size, Trends and Forecast",
    r"CAGR Until 203\d",
    r"Report by (?:Maximize Market Research|Fortune Business Insights|Mordor Intelligence|Grand View Research|ResearchAndMarkets)",
    # 2. 量化機器人股評 / 目標價 / 股息軟文 / 券商資金流快報
    r"Stock 12.?Month Price Target",
    r"Implies \d+% Upside",
    r"Dividend Stocks Behind",
    r"Pays (?:More Than )?\$[\d,]+ a Year",
    r"Faces A Fresh Valuation Test",
    r"Has .* Fallen Below Fair Value",
    r"Gets Fair Value Trim",
    r"Is .* Stock Too Rich On Earnings",
    r"Is The \d+% Undervaluation Compelling",
    r"Do .* Dividends Make Up For",
    r"Why Did .* Raise Its Target on",
    r"3 Key Takeaways for Long-Term Investors",
    r"Does Not Look Attractive After",
    r"2 surging\s+stocks|stocks to buy",
    r"stock price,\s*news,\s*quote\s*(?:&|and)\s*history|Stock Price and Data",
    r"企業情報（決算時期|の株価チャート｜|株価・株式情報|個股概覽\s*\|\s*個股|Seasonal Returns Chart",
    r"Why .* Stock Is Trading (Up|Down) Today|Why .* Rallied Today|Why Is .* Down .* Since Last Earnings",
    r"Stock (?:Could|May) Be \d+% (?:Over|Under)valued|Could .* Be \d+% (?:Over|Under)valued|Is .* Undervalued Ahead of",
    r"(?:Is|Are) Wall Street (?:Analysts )?Bullish|Stock Seems About Right|What .* Doubters Got Wrong",
    r"underperforms .* when compared to competitors|outperforms competitors on strong trading day",
    r"Company News for (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)|Video Coverage & Expert Talks",
    r"^Form 4 |Dividend Analysis$|Options Market Predicting a Spike|Should Value Investors Buy",
    r"Estimates\s*–\s*IDX:|trades pre-market at EUR|Analysts set IDR .* average target",
    r"主力资金净(?:卖出|买入)|股票行情快报|涨\d+\.\d+%.*基金重仓|涨\d+\.\d+%.*给出.*评级|券商评级观察|机构持仓风向标|大宗交易成交合计",
    r"Securities Fraud Lawsuit|Opportunity to Lead .* Lawsuit|Data Breach Potentially Impacts",
    # 3. 遊戲卡牌、高爾夫贊助賽與生活娛樂雜訊
    r"マジック：ザ・ギャザリング|Magic:\s*The\s*Gathering|スター・トレック|ブースターパック|yu-gi-oh|遊戯王|Vジャンプ|シャドバ|GameWith|ポケモンカード|トレカ",
    r"エリエールレディス|JLPGA|LPGA|ゴルフニュース|リーダーボード|スコア結果|本日の【業種】騰落ランキング|マーケットカレンダー",
    r"Dolly Parton|もちつき大会|猫まんじゅう|重度の紙オタ|100均で|ジッパーバッグ|宝くじと夢のコラボ|IKEA.*(?:ギフトバッグ|巾着袋|ミニ紙袋)",
    r"大觉寺|流水席|烘焙DIY体验课|Chiikawa彩绘机|QC Eco Run|Quezon Memorial Circle|banana shortage hits|100元鈔票快變成銅板",
    r"半導體製程也有PFAS|譚敦慈|氣泡測試|廚房裡的環境荷爾蒙|帶3萬元人民幣闖香港",
    r"Trane Technologies Appoints",
    r"本日の【業種】|E-Trust.*募集開始",
]

# 硬性封鎖噪音媒體/內容農場/百科/社群網域
BLOCKED_PUBLISHERS = [
    "indexbox", "future market insights", "sns insider", "ein presswire",
    "grand view research", "mordor intelligence", "fortune business insights",
    "maximize market research", "research and markets", "facebook", "britannica",
    "gdoゴルフニュース", "alba net", "dazn", "potato news today", "limo",
    "gamewith", "yu-gi-oh.jp", "digital pr platform", "classaction.org",
    "wboc tv", "證券之星", "证券之星", "ねとらぼ", "tvbs 健康2.0",
    "愛媛マンダリンパイレーツ", "business insider", "cnn",
]

# 情報源權威分級 (Tier 1: +1.8, Tier 2: +0.8, Tier 3: -1.2)
TIER1_PUBLISHERS = [
    "packaging dive", "fastmarkets", "risi", "reuters", "bloomberg", "lesprom",
    "fordaq", "wood central", "resource recycling", "recycling today", "pulp & paper",
    "tissue world", "euwid", "packaging europe", "pulpapernews", "packaging insights",
    "european commission", "environment.ec.europa.eu",
    "the straits times", "the business times", "the jakarta post",
    "日本経済新聞", "日刊工業新聞", "ニュースイッチ", "時事ドットコム", "朝日新聞",
    "nhk", "工商時報", "經濟日報", "自由時報", "中央社", "紙業網", "纸业网", "卓創",
    "生意社", "證券時報", "证券时报", "上海證券報", "upm.com", "storaenso.com", "esg遠見"
]

TIER2_PUBLISHERS = [
    "packaging gateway", "food processing", "bnamericas", "met magazine",
    "papnews", "metissue", "sustainable japan", "vietnam economic times", "plastics news",
    "valor international", "corridor business journal", "central penn business journal",
    "pkn packaging news", "waste management review", "food & beverage industry news",
    "indonesia business post", "bangkok post", "sustainability online", "stibbe",
    "smithers", "environment+energy leader", "hortidaily", "pr times",
    "財訊", "鉅亨網", "moneydj", "東方財富", "东方财富", "新浪", "中財網", "中财网",
    "搜狐", "tradingview", "愛媛新聞", "tbs news", "信傳媒", "富聯網", "中国经营网",
    "央广网", "ログミーfinance", "文轩新闻"
]

TIER3_NOISE_PUBLISHERS = [
    "the motley fool", "barchart", "marketbeat", "simply wall st", "insider monkey",
    "zacks", "investing.com", "trefis", "株探", "kalkine", "cmoney投資網誌", "凤凰网", "sohu"
]


def extract_publisher(clean_title, fallback_source):
    """從 Google News 標題尾端萃取真實發布媒體名稱"""
    if " - " in clean_title:
        parts = clean_title.rsplit(" - ", 1)
        if 1 < len(parts[1]) <= 42:
            return parts[0].strip(), parts[1].strip()
    return clean_title, fallback_source


def evaluate_source_tier(publisher, source_name):
    """判定來源權威等級 (Tier 1 / Tier 2 / Tier 3)"""
    combined = f"{publisher} {source_name}".lower()
    for t3 in TIER3_NOISE_PUBLISHERS:
        if t3 in combined:
            return "Tier 3 (一般聚合)", -1.2
    for t1 in TIER1_PUBLISHERS:
        if t1 in combined:
            return "Tier 1 (權威一手)", 1.8
    for t2 in TIER2_PUBLISHERS:
        if t2 in combined:
            return "Tier 2 (主流專業)", 0.8
    return "Tier 2 (主流專業)", 0.3


def parse_pub_date(pub_date_str):
    """解析 RSS/Atom 時間戳並回傳 UTC datetime 與 YYYY-MM-DD 字串"""
    if not pub_date_str:
        return None, ""
    try:
        dt = parsedate_to_datetime(pub_date_str.strip())
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        else:
            dt = dt.astimezone(timezone.utc)
        return dt, dt.strftime("%Y-%m-%d")
    except Exception:
        m = re.search(r"(\d{4}-\d{2}-\d{2})", pub_date_str)
        if m:
            try:
                dt = datetime.strptime(m.group(1), "%Y-%m-%d").replace(tzinfo=timezone.utc)
                return dt, m.group(1)
            except Exception:
                pass
    return None, ""


def detect_regulatory_pillars(title, topics):
    """識別新聞歸屬之法規與政策專柱（對短英文縮寫強制字邊界比對，避免 Arla 誤中 ARL）"""
    low = title.lower()
    matched = []
    for pillar, kws in REGULATORY_PILLARS.items():
        for kw in kws:
            kw_s = kw.strip()
            if kw_s.isascii() and len(kw_s) <= 5 and " " not in kw_s:
                if re.search(rf"\b{re.escape(kw_s)}\b", low):
                    matched.append(pillar)
                    break
            elif kw in low:
                matched.append(pillar)
                break
    return matched


def is_noise_article(title, publisher, entities, topics, reg_pillars):
    """多語反噪音、網域硬封鎖與語境消歧閘門 v8.0"""
    pub_lower = (publisher or "").lower()
    for bp in BLOCKED_PUBLISHERS:
        if bp in pub_lower:
            return True, f"Blocked noise publisher: {bp}"

    full_text = f"{title} - {publisher}"
    for pat in NEGATIVE_PATTERNS:
        if re.search(pat, full_text, re.IGNORECASE):
            return True, f"Matched negative pattern: {pat}"

    # 消歧規則 1：日本包裝袋檢索避免卡牌「ザ・パック」誤入
    if any(k in full_text for k in ["デッキ", "カード", "コレクション", "ブースター"]):
        if not any(k in full_text for k in ["製紙", "王子", "日本製紙", "段ボール", "紙袋", "パッケージ"]):
            return True, "TCG card pack false positive"

    # 消歧規則 2：確保至少具備造紙/包裝/林業/能源海運/相關法規核心詞彙
    core_industry_terms = [
        "pulp", "paper", "paperboard", "containerboard", "packaging", "corrugated",
        "fiber", "fibre", "woodchip", "carton", "mill", "tissue", "forestry", "eucalyptus",
        "ppwr", "eudr", "pfhxa", "pfas", "cbam", "apco", "occ", "nbsk", "bhkp", "scfi", "bdi",
        "baltic dry", "coal", "kraftliner", "bagasse", "molded", "moulded",
        "造紙", "造纸", "紙業", "纸业", "紙漿", "纸浆", "木片", "工紙", "工纸",
        "紙箱", "纸箱", "紙器", "纸器", "製紙", "パルプ", "段ボール", "白卡", "瓦楞",
        "牛卡", "廢紙", "废纸", "紙杯", "纸杯", "紙袋", "纸袋", "紙容器", "纸容器",
        "餐盒", "沼氣", "碳費", "動力煤", "动力煤", "運價", "运价", "包材", "紙パック"
    ]
    if not entities and not reg_pillars:
        if not any(term in full_text.lower() for term in core_industry_terms):
            return True, "No industry entity, regulation, or core keyword"

    # 消歧規則 3：若只有一般新聞詞（無造紙/包裝/法規/大宗物流關鍵詞）一律攔截
    if not any(term in full_text.lower() for term in core_industry_terms) and not entities:
        return True, "Off-topic general article"

    return False, ""


def classify_supply_chain_and_signal(topics, title, reg_pillars):
    """自動歸類供應鏈環節與決策信號類別"""
    t_set = set(topics)
    if reg_pillars or any(k in t_set for k in ["綠色法規與ESG", "包裝禁塑法規與認證", "貿易救濟與關稅"]):
        # 若有明確法規柱或政策標籤，優先標示法規環節（除非核心是原料價格/產能）
        if reg_pillars and "價格與調幅" not in t_set:
            stage = "⚖️ 政策・全球法規與合規"
        elif "大宗木片與原料" in t_set:
            stage = "🧪 上中游・木漿/廢紙/木片"
        else:
            stage = "⚖️ 政策・全球法規與合規"
    elif "能源與海運物流" in t_set:
        stage = "🚢 總經・能源與海運物流"
    elif "大宗木片與原料" in t_set:
        stage = "🧪 上中游・木漿/廢紙/木片"
    elif any(k in t_set for k in ["食品包裝與容器", "紙袋與手提包裝", "紙杯與飲品容器", "紙模塑與植纖餐具", "食品紙盒與折疊盒", "無塑無氟與阻隔塗層"]):
        stage = "🍱 下游・食品包裝與替塑容器"
    else:
        stage = "🏭 中游・造紙與箱板紙廠"

    # 決策信號類別
    if "價格與調幅" in t_set:
        sig = "🔴 價格與利差信號"
    elif reg_pillars or any(k in t_set for k in ["綠色法規與ESG", "包裝禁塑法規與認證", "貿易救濟與關稅"]):
        sig = "🟠 法規與合規預警"
    elif "財報與併購" in t_set:
        sig = "🟢 財報與資本運作"
    elif "產能與營運" in t_set:
        sig = "🟣 產能與工廠動態"
    elif "能源與海運物流" in t_set:
        sig = "⚡ 能源與海運物流"
    else:
        sig = "🔵 新材與包裝轉型"

    return stage, sig


def analyze_article(raw_title, source_name):
    headline, publisher = extract_publisher(raw_title, source_name)
    entities = []
    topics = []
    score = 2.5

    # 1. 實體識別（加入上限封頂：最多計入 2 個實體加分，防堵 SEO 堆砌洗分）
    for kw, entity_tag in ENTITY_MAP.items():
        if kw.lower() in headline.lower():
            if entity_tag not in entities:
                entities.append(entity_tag)
    score += min(len(entities), 2) * 1.6

    # 2. 主題識別
    for topic, kws in TOPIC_KEYWORDS.items():
        for kw in kws:
            if kw.lower() in headline.lower():
                if topic not in topics:
                    topics.append(topic)
                    if topic in ["價格與調幅", "產能與營運", "綠色法規與ESG", "財報與併購"]:
                        score += 1.8
                    elif topic in ["紙袋與手提包裝", "紙模塑與植纖餐具", "紙杯與飲品容器", "無塑無氟與阻隔塗層", "大宗木片與原料", "能源與海運物流", "貿易救濟與關稅"]:
                        score += 1.5
                    else:
                        score += 1.0
                break

    # 3. 法規專柱識別
    reg_pillars = detect_regulatory_pillars(headline, topics)
    if reg_pillars:
        score += 1.2

    # 4. 抽取關鍵量化數值 (價格、百分比、噸數、金額)
    number_matches = re.findall(
        r'(\+?\$?\d+[\d,\.]*\s*(?:元|萬|億|%|美元|美噸|短噸|萬噸|百萬|十億|億日圓|億元|萬度|dollars?|tons?|tonnes?|EUR|RMB|BRL|USD|NT\$|billion|million|/噸|/ton|/MT|/ST|年|ヶ月|トン))',
        headline,
        re.IGNORECASE,
    )
    if number_matches:
        score += 0.7

    # 5. 情報源權威分級加權
    tier_label, tier_delta = evaluate_source_tier(publisher, source_name)
    score += tier_delta

    score = max(1.0, min(round(score, 1), 10.0))
    stage, signal_type = classify_supply_chain_and_signal(topics, headline, reg_pillars)

    return {
        "headline": headline,
        "publisher": publisher,
        "tier": tier_label,
        "entities": entities,
        "topics": topics,
        "regulatory_pillars": reg_pillars,
        "numbers": number_matches,
        "score": score,
        "supply_chain_stage": stage,
        "signal_type": signal_type,
    }


def compute_title_tokens(headline):
    """將中英日標題切分為標準化 Token 與雙字元集合，供近重複聚類使用"""
    clean = re.sub(r"[^\w\u4e00-\u9fff\u3040-\u30ff]+", " ", headline.lower()).strip()
    en_tokens = set(w for w in clean.split() if len(w) > 2 and not w.isdigit())
    cjk_chars = re.sub(r"[^\u4e00-\u9fff\u3040-\u30ff]", "", headline)
    cjk_bigrams = set(cjk_chars[i:i+2] for i in range(len(cjk_chars) - 1)) if len(cjk_chars) >= 2 else set()
    return en_tokens | cjk_bigrams


def jaccard_similarity(set_a, set_b):
    if not set_a or not set_b:
        return 0.0
    inter = len(set_a & set_b)
    union = len(set_a | set_b)
    return inter / union if union else 0.0


# ═════════════════════════════════════════════════════════════════════════
# 3. 高效併發抓取器與四層品質過濾管線 (RSS + Atom Concurrent Fetcher)
# ═════════════════════════════════════════════════════════════════════════

def fetch_single_feed(source_tuple):
    region_name, source_name, url, limit, max_age_days, since_dt, until_dt = source_tuple
    req = urllib.request.Request(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36'
    })
    items_data = []
    stats = {"raw_fetched": 0, "expired_dropped": 0, "noise_dropped": 0}
    now_utc = datetime.now(timezone.utc)

    try:
        with urllib.request.urlopen(req, timeout=12) as response:
            content = response.read()
        root = ET.fromstring(content)
        # 支援標準 RSS (<item>) 與 Atom (<entry>)
        items = root.findall('.//item')
        is_atom = False
        if not items:
            items = root.findall('.//{http://www.w3.org/2005/Atom}entry')
            is_atom = True
        items = items[:limit]
        stats["raw_fetched"] = len(items)

        for item in items:
            if is_atom:
                t_el = item.find('{http://www.w3.org/2005/Atom}title')
                raw_title = t_el.text if t_el is not None and t_el.text else 'No Title'
                p_el = item.find('{http://www.w3.org/2005/Atom}updated') or item.find('{http://www.w3.org/2005/Atom}published')
                pubDate = p_el.text if p_el is not None and p_el.text else ''
                l_el = item.find('{http://www.w3.org/2005/Atom}link')
                link = l_el.attrib.get('href', '') if l_el is not None else ''
            else:
                t_el = item.find('title')
                raw_title = t_el.text if t_el is not None and t_el.text else 'No Title'
                p_el = item.find('pubDate')
                pubDate = p_el.text if p_el is not None and p_el.text else ''
                l_el = item.find('link')
                link = l_el.text if l_el is not None and l_el.text else ''

            clean_title = html.unescape(raw_title.strip())

            # [Gate 1] 確定性時效與日期視窗過濾
            pub_dt, iso_date = parse_pub_date(pubDate)
            if pub_dt is not None:
                if since_dt is not None and pub_dt < since_dt:
                    stats["expired_dropped"] += 1
                    continue
                if until_dt is not None and pub_dt > until_dt:
                    stats["expired_dropped"] += 1
                    continue
                if since_dt is None and until_dt is None:
                    age_days = (now_utc - pub_dt).total_seconds() / 86400.0
                    if age_days > max_age_days:
                        stats["expired_dropped"] += 1
                        continue
            else:
                iso_date = now_utc.strftime("%Y-%m-%d")

            analysis = analyze_article(clean_title, source_name)

            # [Gate 2] 零汙染反噪音與語境消歧過濾
            is_noise, _ = is_noise_article(
                analysis["headline"],
                analysis["publisher"],
                analysis["entities"],
                analysis["topics"],
                analysis["regulatory_pillars"],
            )
            if is_noise:
                stats["noise_dropped"] += 1
                continue

            items_data.append({
                "region": region_name,
                "source": source_name,
                "publisher": analysis["publisher"],
                "tier": analysis["tier"],
                "title": clean_title,
                "headline": analysis["headline"],
                "pub_date": pubDate.strip(),
                "iso_date": iso_date,
                "link": link.strip(),
                "entities": analysis["entities"],
                "topics": analysis["topics"],
                "regulatory_pillars": analysis["regulatory_pillars"],
                "numbers": analysis["numbers"],
                "supply_chain_stage": analysis["supply_chain_stage"],
                "signal_type": analysis["signal_type"],
                "score": analysis["score"],
                "corroboration_count": 1,
                "_tokens": compute_title_tokens(analysis["headline"]),
            })
    except Exception:
        pass
    return region_name, source_name, items_data, stats


def deduplicate_and_cluster(articles):
    """[Gate 3] 語義事件聚類與近重複去重"""
    sorted_arts = sorted(articles, key=lambda x: (x["score"], x["iso_date"]), reverse=True)
    clusters = []

    for art in sorted_arts:
        norm_hl = re.sub(r"\s+", " ", art["headline"].lower().strip())
        if len(norm_hl) <= 5:
            continue

        merged = False
        for primary in clusters:
            prim_hl = re.sub(r"\s+", " ", primary["headline"].lower().strip())
            if norm_hl == prim_hl:
                primary["corroboration_count"] += 1
                merged = True
                break

            sim = jaccard_similarity(art["_tokens"], primary["_tokens"])
            same_entity = bool(set(art["entities"]) & set(primary["entities"]))
            if sim >= 0.48 or (same_entity and sim >= 0.36):
                primary["corroboration_count"] += 1
                primary["score"] = min(10.0, round(primary["score"] + 0.3, 1))
                # 合併法規標籤與數據
                for rp in art["regulatory_pillars"]:
                    if rp not in primary["regulatory_pillars"]:
                        primary["regulatory_pillars"].append(rp)
                merged = True
                break

        if not merged:
            clusters.append(art)

    for c in clusters:
        c.pop("_tokens", None)
    clusters.sort(key=lambda x: (x["score"], x["corroboration_count"], x["iso_date"]), reverse=True)
    return clusters


def build_executive_synthesis(all_articles):
    """[v8.0] 自動彙整六大核心產業維度總結、法規專報與量化快查表"""
    regulatory_radar = {}
    for art in all_articles:
        for pillar in art["regulatory_pillars"]:
            regulatory_radar.setdefault(pillar, []).append({
                "headline": art["headline"],
                "iso_date": art["iso_date"],
                "publisher": art["publisher"],
                "score": art["score"],
                "link": art["link"],
            })

    sector_buckets = {
        "⚖️ 法規、禁塑與關稅動態": [],
        "🧪 木漿、廢紙與上游木片": [],
        "🏭 造紙產能、箱板紙與報價": [],
        "🍱 食品包裝、紙袋與無氟替塑": [],
        "🏢 企業財報、分拆與併購佈局": [],
        "🚢 能源、煤炭與海運物流": [],
    }
    for art in all_articles:
        t_set = set(art["topics"])
        if art["regulatory_pillars"] or "綠色法規與ESG" in t_set or "貿易救濟與關稅" in t_set:
            sector_buckets["⚖️ 法規、禁塑與關稅動態"].append(art)
        if "大宗木片與原料" in t_set:
            sector_buckets["🧪 木漿、廢紙與上游木片"].append(art)
        if "價格與調幅" in t_set or "產能與營運" in t_set:
            sector_buckets["🏭 造紙產能、箱板紙與報價"].append(art)
        if any(k in t_set for k in ["食品包裝與容器", "紙袋與手提包裝", "紙杯與飲品容器", "紙模塑與植纖餐具", "食品紙盒與折疊盒", "無塑無氟與阻隔塗層"]):
            sector_buckets["🍱 食品包裝、紙袋與無氟替塑"].append(art)
        if "財報與併購" in t_set:
            sector_buckets["🏢 企業財報、分拆與併購佈局"].append(art)
        if "能源與海運物流" in t_set:
            sector_buckets["🚢 能源、煤炭與海運物流"].append(art)

    sector_summaries = {}
    for sec_name, arts in sector_buckets.items():
        top_sec = arts[:4]
        sector_summaries[sec_name] = {
            "count": len(arts),
            "highlights": [
                {
                    "iso_date": a["iso_date"],
                    "score": a["score"],
                    "headline": a["headline"],
                    "publisher": a["publisher"],
                    "numbers": a["numbers"],
                    "link": a["link"],
                }
                for a in top_sec
            ],
        }

    quant_highlights = [
        {
            "iso_date": a["iso_date"],
            "score": a["score"],
            "numbers": a["numbers"],
            "headline": a["headline"],
            "publisher": a["publisher"],
            "stage": a["supply_chain_stage"],
        }
        for a in all_articles
        if a["numbers"] and a["score"] >= 5.0
    ][:15]

    return regulatory_radar, sector_summaries, quant_highlights


def sync_top_signals_to_db(articles, fetch_time_str, stats_summary):
    """將高價值情報自動同步寫入 SQLite `paperluz.db` 的 `industry_news` 與 `pipeline_logs`"""
    if not os.path.exists(DB_PATH):
        return 0
    ingested = 0
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS industry_news (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                article_id TEXT NOT NULL,
                title TEXT NOT NULL,
                region TEXT NOT NULL,
                category TEXT NOT NULL,
                tags TEXT NOT NULL,
                publish_date TEXT NOT NULL,
                obs_date TEXT NOT NULL,
                source TEXT NOT NULL,
                source_url TEXT,
                summary TEXT NOT NULL,
                impact_level TEXT CHECK(impact_level IN ('high', 'med', 'low')),
                selected_for_report INTEGER DEFAULT 0,
                status TEXT DEFAULT 'candidate' CHECK(status IN ('candidate', 'approved', 'archived')),
                updated_at TEXT DEFAULT (datetime('now', 'localtime')),
                UNIQUE(article_id)
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS pipeline_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id TEXT NOT NULL,
                run_date TEXT NOT NULL,
                records_ingested INTEGER DEFAULT 0,
                records_audited INTEGER DEFAULT 0,
                errors_count INTEGER DEFAULT 0,
                status TEXT NOT NULL,
                log_summary TEXT,
                created_at TEXT DEFAULT (datetime('now', 'localtime'))
            )
        """)
        obs_date = datetime.now().strftime("%Y-%m-%d")

        for art in articles:
            if art["score"] < 5.2:
                continue
            hash_id = hashlib.md5(art["headline"].encode("utf-8")).hexdigest()[:8].upper()
            article_id = f"AUTO_{art['iso_date'].replace('-', '')}_{hash_id}"
            region_code = "GLOBAL"
            if "🇺🇸" in art["region"]:
                region_code = "US"
            elif "🇪🇺" in art["region"]:
                region_code = "EU"
            elif "🇯🇵" in art["region"]:
                region_code = "JP"
            elif "🇨🇳" in art["region"]:
                region_code = "CN"
            elif "🇹🇼" in art["region"]:
                region_code = "TW"
            elif "🇨🇱" in art["region"] or "🇧🇷" in art["region"]:
                region_code = "LATAM"
            elif "🇦🇺" in art["region"] or "🇳🇿" in art["region"]:
                region_code = "ANZ"
            elif "🇮🇩" in art["region"]:
                region_code = "SEA"
            elif "⚖️" in art["region"]:
                region_code = "REG"

            tags_list = art["topics"] + art["regulatory_pillars"] + [e.replace("🏢 ", "") for e in art["entities"]]
            tags_json = json.dumps(tags_list, ensure_ascii=False)
            impact = "high" if art["score"] >= 7.2 else "med"
            reg_note = f"｜法規: {', '.join(art['regulatory_pillars'])}" if art["regulatory_pillars"] else ""
            summary = f"[{art['supply_chain_stage']}｜{art['signal_type']}] 來源: {art['publisher']} ({art['tier']})｜多源印證: {art['corroboration_count']} 篇{reg_note}"

            cur.execute("""
                INSERT INTO industry_news (
                    article_id, title, region, category, tags, publish_date, obs_date,
                    source, source_url, summary, impact_level, selected_for_report, status
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, 'candidate')
                ON CONFLICT(article_id) DO UPDATE SET
                    summary=excluded.summary,
                    tags=excluded.tags,
                    obs_date=excluded.obs_date,
                    impact_level=excluded.impact_level,
                    updated_at=datetime('now', 'localtime')
            """, (
                article_id, art["headline"], region_code, art["signal_type"],
                tags_json, art["iso_date"], obs_date, art["publisher"],
                art["link"], summary, impact
            ))
            ingested += 1

        run_id = f"NEWS_V8_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        cur.execute("""
            INSERT INTO pipeline_logs (run_id, run_date, records_ingested, records_audited, errors_count, status, log_summary)
            VALUES (?, ?, ?, ?, 0, 'SUCCESS', ?)
        """, (run_id, fetch_time_str, ingested, stats_summary["raw_fetched"], json.dumps(stats_summary, ensure_ascii=False)))

        conn.commit()
        conn.close()
    except Exception as exc:
        print(f"  ⚠️ SQLite 同步告警: {exc}", file=sys.stderr)
    return ingested


def run_news_aggregation(
    save_snapshot=False,
    quiet=False,
    top_signals=12,
    max_age_days=14,
    since_str=None,
    until_str=None,
    out_date=None,
    update_portal=True,
):
    start_time = datetime.now()
    now_str = start_time.strftime('%Y-%m-%d %H:%M:%S')
    date_str = out_date or start_time.strftime('%Y-%m-%d')

    since_dt = datetime.strptime(since_str, "%Y-%m-%d").replace(tzinfo=timezone.utc) if since_str else None
    until_dt = (datetime.strptime(until_str, "%Y-%m-%d").replace(tzinfo=timezone.utc) + timedelta(days=1) - timedelta(seconds=1)) if until_str else None

    # 若指定 --since，自動放寬 Google News when:Nd 以確保抓取完整視窗
    rss_window_days = max_age_days
    if since_dt is not None:
        delta_days = max(7, int((datetime.now(timezone.utc) - since_dt).total_seconds() / 86400.0) + 2)
        rss_window_days = max(rss_window_days, min(delta_days, 45))

    if not quiet:
        win_label = f"{since_str or '...'} ~ {until_str or date_str}" if (since_str or until_str) else f"近 {max_age_days} 天"
        print(f"[{now_str}] 🚀 啟動 {ENGINE_VERSION}")
        print(f"📅 情報抓取視窗: {win_label} ｜ 輸出快照日期: {date_str}")
        print("=" * 86)

    tasks = []
    for region_name, feeds in REGIONAL_FEEDS.items():
        for source_name, url in feeds.items():
            eff_url = re.sub(r"when:\d+d", f"when:{rss_window_days}d", url) if "news.google.com" in url else url
            tasks.append((region_name, source_name, eff_url, 10, max_age_days, since_dt, until_dt))

    raw_candidates = []
    gate_stats = {"raw_fetched": 0, "expired_dropped": 0, "noise_dropped": 0, "feeds_total": len(tasks)}

    with ThreadPoolExecutor(max_workers=16) as executor:
        futures = [executor.submit(fetch_single_feed, task) for task in tasks]
        for future in as_completed(futures):
            region_name, source_name, items, st = future.result()
            gate_stats["raw_fetched"] += st["raw_fetched"]
            gate_stats["expired_dropped"] += st["expired_dropped"]
            gate_stats["noise_dropped"] += st["noise_dropped"]
            raw_candidates.extend(items)

    all_articles = deduplicate_and_cluster(raw_candidates)
    gate_stats["duplicates_merged"] = len(raw_candidates) - len(all_articles)
    gate_stats["clean_signals"] = len(all_articles)

    categories = {r: [] for r in REGIONAL_FEEDS.keys()}
    by_region_source = {r: {} for r in REGIONAL_FEEDS.keys()}
    for art in all_articles:
        by_region_source[art["region"]].setdefault(art["source"], []).append(art)

    for r, src_dict in by_region_source.items():
        for s, arts in src_dict.items():
            categories[r].append({"source": s, "articles": arts})

    stage_breakdown = {}
    for art in all_articles:
        st = art["supply_chain_stage"]
        stage_breakdown[st] = stage_breakdown.get(st, 0) + 1

    regulatory_radar, sector_summaries, quant_highlights = build_executive_synthesis(all_articles)
    top_picks = all_articles[:top_signals]
    db_synced_count = sync_top_signals_to_db(all_articles, now_str, gate_stats) if save_snapshot else 0

    aggregated_results = {
        "engine_version": ENGINE_VERSION,
        "fetch_time": now_str,
        "date": date_str,
        "window": {"since": since_str, "until": until_str, "max_age_days": max_age_days},
        "quality_gate_stats": gate_stats,
        "supply_chain_breakdown": stage_breakdown,
        "total_articles": len(all_articles),
        "top_signals": top_picks,
        "regulatory_radar": regulatory_radar,
        "sector_summaries": sector_summaries,
        "quant_highlights": quant_highlights,
        "categories": categories,
    }

    if not quiet:
        elapsed = (datetime.now() - start_time).total_seconds()
        print(f"⚡ 抓取、清洗與多維度總結完畢！耗時: {elapsed:.2f}s (涵蓋 {gate_stats['feeds_total']} 個情報源)")
        print(
            f"🛡️ 【四層品質閘門】原始: {gate_stats['raw_fetched']} 則 ➔ "
            f"剔除視窗外/過期: {gate_stats['expired_dropped']} 則 ｜ "
            f"攔截噪音/假研報: {gate_stats['noise_dropped']} 則 ｜ "
            f"聚類合併重複: {gate_stats['duplicates_merged']} 則 ➔ "
            f"淨化高價值情報: {len(all_articles)} 則\n"
        )

        print(f"🔥 【本週 Top {len(top_picks)} 重磅決策信號 (Priority Institutional Signals)】")
        print("-" * 86)
        for idx, item in enumerate(top_picks, 1):
            ent_str = " ".join([f"`{e}`" for e in item["entities"]]) if item["entities"] else ""
            top_str = " ".join([f"[{t}]" for t in item["topics"]]) if item["topics"] else ""
            reg_str = " ".join([f"<{r}>" for r in item["regulatory_pillars"]]) if item["regulatory_pillars"] else ""
            corr_str = f" 🔥({item['corroboration_count']}源印證)" if item["corroboration_count"] > 1 else ""
            print(f"  {idx}. [{item['score']}★ | {item['signal_type']}] {item['headline']}{corr_str}")
            print(f"     環節: {item['supply_chain_stage']} ｜ 標籤: {ent_str} {top_str} {reg_str}")
            print(f"     日期: {item['iso_date']} ｜ 媒體: {item['publisher']} ({item['tier']})")

        print("\n⚖️ 【全球與台灣法規雷達專報 (Regulatory Radar)】")
        print("-" * 86)
        for pillar, r_items in sorted(regulatory_radar.items(), key=lambda x: len(x[1]), reverse=True):
            print(f"  📌 {pillar} ({len(r_items)} 則)")
            for ri in r_items[:3]:
                print(f"     • [{ri['iso_date']}] [{ri['score']}★] {ri['headline']} — {ri['publisher']}")

        print("=" * 86)

    if save_snapshot:
        os.makedirs(SNAPSHOT_DIR, exist_ok=True)
        json_path = os.path.join(SNAPSHOT_DIR, f"news_snapshot_{date_str}.json")
        md_path = os.path.join(SNAPSHOT_DIR, f"news_snapshot_{date_str}.md")

        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(aggregated_results, f, ensure_ascii=False, indent=2)

        portal_json_path = os.path.join(SCRIPT_DIR, "Reports", "data", "latest_intelligence.json")
        if update_portal:
            portal_payload = {
                "engine_version": ENGINE_VERSION,
                "fetch_time": now_str,
                "date": date_str,
                "quality_gate_stats": gate_stats,
                "supply_chain_breakdown": stage_breakdown,
                "total_articles": len(all_articles),
                "top_signals": all_articles[:15],
                "regulatory_radar": regulatory_radar,
                "sector_summaries": sector_summaries,
                "quant_highlights": quant_highlights,
            }
            with open(portal_json_path, "w", encoding="utf-8") as f:
                json.dump(portal_payload, f, ensure_ascii=False, indent=2)

        with open(md_path, "w", encoding="utf-8") as f:
            f.write(f"# Paperluz 全球與亞洲紙業情報週報快照（{date_str}）\n\n")
            win_desc = f"{since_str} ～ {until_str}" if (since_str and until_str) else f"近 {max_age_days} 天"
            f.write(
                f"> **產出時間**：{now_str} ｜ **系統版本**：Paperluz Engine v8.0 ｜ **情報視窗**：{win_desc} ｜ "
                f"**淨化有效情報**：{len(all_articles)} 則（涵蓋 {gate_stats['feeds_total']} 情報源，原始抓取 {gate_stats['raw_fetched']} 則，"
                f"剔除過期/視窗外 {gate_stats['expired_dropped']} 則、攔截噪音/假研報 {gate_stats['noise_dropped']} 則、事件聚類合併 {gate_stats['duplicates_merged']} 則）\n\n"
            )

            # 1. 六大維度自動總結
            f.write("## 🧠 六大產業維度自動執行摘要 (Multi-Dimension Executive Synthesis)\n\n")
            for sec_name, sec_data in sector_summaries.items():
                f.write(f"### {sec_name}（共 {sec_data['count']} 則）\n\n")
                if not sec_data["highlights"]:
                    f.write("- *本週期此維度無重大異動，建議持續監控*\n\n")
                else:
                    for h in sec_data["highlights"]:
                        num_tag = f" `📊 {', '.join(h['numbers'])}`" if h["numbers"] else ""
                        f.write(f"- **[{h['iso_date']}]** {h['headline']} — *{h['publisher']}* (`{h['score']}★`){num_tag}｜[原文]({h['link']})\n")
                    f.write("\n")

            # 2. 法規雷達專報
            f.write("---\n\n## ⚖️ 全球與台灣法規動態專報 (Global & Taiwan Regulatory Radar)\n\n")
            if not regulatory_radar:
                f.write("*本週期無新增重大法規變動*\n\n")
            else:
                f.write("| 法規與政策專柱 | 動態則數 | 最新代表事件與媒體來源 |\n|:---|:---:|:---|\n")
                for pillar, r_items in sorted(regulatory_radar.items(), key=lambda x: len(x[1]), reverse=True):
                    lead = r_items[0]
                    f.write(f"| **{pillar}** | **{len(r_items)} 則** | [{lead['iso_date']}] {lead['headline']}（*{lead['publisher']}*） |\n")
                f.write("\n")
                for pillar, r_items in sorted(regulatory_radar.items(), key=lambda x: len(x[1]), reverse=True):
                    f.write(f"### {pillar}\n\n")
                    for ri in r_items:
                        f.write(f"- **[{ri['iso_date']}]** {ri['headline']} — *{ri['publisher']}* (`{ri['score']}★`)｜[閱讀原文]({ri['link']})\n")
                    f.write("\n")

            # 3. 供應鏈環節分布
            f.write("---\n\n## 📊 供應鏈情報環節分布 (Supply Chain Coverage)\n\n")
            f.write("| 供應鏈與決策維度 | 淨化情報數 | 佔比 |\n|:---|:---:|:---:|\n")
            for st_name, st_cnt in sorted(stage_breakdown.items(), key=lambda x: x[1], reverse=True):
                pct = (st_cnt / len(all_articles) * 100) if all_articles else 0
                f.write(f"| {st_name} | **{st_cnt} 則** | {pct:.1f}% |\n")
            f.write("\n")

            # 4. 量化數據快查表
            if quant_highlights:
                f.write("## 🔢 本週量化數據快查矩陣 (Quantitative Data Highlights)\n\n")
                f.write("| 日期 | 關鍵數據 | 事件標題 | 來源媒體 |\n|:---:|:---|:---|:---|\n")
                for q in quant_highlights:
                    f.write(f"| {q['iso_date']} | `{', '.join(q['numbers'])}` | {q['headline']} | {q['publisher']} |\n")
                f.write("\n")

            # 5. Top Signals
            f.write(f"---\n\n## 🌟 本週 Top {len(top_picks)} 特急重大決策信號 (Priority Institutional Signals)\n\n")
            for idx, item in enumerate(top_picks, 1):
                ent_str = " ".join([f"`{e}`" for e in item["entities"]])
                top_str = " ".join([f"`#{t}`" for t in item["topics"]])
                reg_str = " ".join([f"`{r}`" for r in item["regulatory_pillars"]])
                corr_badge = f" ｜ **多源印證**：`{item['corroboration_count']} 篇報導`" if item["corroboration_count"] > 1 else ""
                f.write(f"### {idx}. {item['headline']}\n")
                f.write(f"- **重要度評分**：`{item['score']} / 10.0` ｜ **信號屬性**：`{item['signal_type']}` ｜ **供應鏈環節**：`{item['supply_chain_stage']}`{corr_badge}\n")
                if ent_str or top_str or reg_str:
                    f.write(f"- **實體、主題與法規標籤**：{ent_str} {top_str} {reg_str}\n")
                if item['numbers']:
                    f.write(f"- **關鍵量化數據**：`{', '.join(item['numbers'])}`\n")
                f.write(f"- **發布日期**：`{item['iso_date']}` ｜ **權威來源**：{item['publisher']} (`{item['tier']}`)\n")
                f.write(f"- **原文鏈接**：[閱讀原文]({item['link']})\n\n")

            # 6. 分區彙總
            f.write("---\n\n## 🌐 分區情報彙總 (Regional & Sector Breakdown)\n\n")
            for region, source_list in categories.items():
                f.write(f"### 📁 {region}\n\n")
                if not source_list:
                    f.write("*本週期無重大異動或待人工補充*\n\n")
                for s in source_list:
                    f.write(f"#### 📌 {s['source']}\n\n")
                    for it in s["articles"]:
                        num_str = f" `(數據: {', '.join(it['numbers'])})`" if it['numbers'] else ""
                        corr_str = f" `[{it['corroboration_count']}源印證]`" if it['corroboration_count'] > 1 else ""
                        reg_str = f" `[{', '.join(it['regulatory_pillars'])}]`" if it['regulatory_pillars'] else ""
                        f.write(f"- **{it['headline']}** — *{it['publisher']}*{num_str}{corr_str}{reg_str}\n")
                        f.write(f"  - 評分: `{it['score']}` ｜ 環節: `{it['supply_chain_stage']}` ｜ 日期: `{it['iso_date']}` ｜ [連結]({it['link']})\n")
                    f.write("\n")
            f.write("---\n*© 2026 光網資訊 Luznet ∕ Paperluz 產業情報. All rights reserved.*\n")

        if not quiet:
            print(
                f"\n📄 快照與資料庫落盤完成：\n"
                f"   - JSON:   {json_path}\n"
                f"   - MD:     {md_path}\n"
                f"   - Portal: {'已更新 ' + portal_json_path if update_portal else '略過 (--no-portal)'}\n"
                f"   - DB:     已自動同步 {db_synced_count} 則高分情報至 paperluz.db"
            )

    return aggregated_results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Paperluz 全球與亞洲紙業情報自動聚合引擎 (v8.0)")
    parser.add_argument("--save", action="store_true", help="自動將抓取結果保存至 Reports/data/news_snapshots/ (JSON + MD) 並同步至 SQLite")
    parser.add_argument("--quiet", action="store_true", help="靜音模式，僅執行與存檔不輸出詳細清單")
    parser.add_argument("--top", type=int, default=12, help="萃取 Top N 條核心信號 (預設 12)")
    parser.add_argument("--days", type=int, default=14, help="時效過濾最大天數 (預設 14 天)")
    parser.add_argument("--since", type=str, default=None, help="起始日期過濾 (YYYY-MM-DD，含當日)")
    parser.add_argument("--until", type=str, default=None, help="結束日期過濾 (YYYY-MM-DD，含當日)")
    parser.add_argument("--out-date", type=str, default=None, help="指定輸出快照檔名日期 (YYYY-MM-DD，預設為今日)")
    parser.add_argument("--no-portal", action="store_true", help="存檔歷史快照時不覆寫 latest_intelligence.json")
    args = parser.parse_args()

    run_news_aggregation(
        save_snapshot=args.save,
        quiet=args.quiet,
        top_signals=args.top,
        max_age_days=args.days,
        since_str=args.since,
        until_str=args.until,
        out_date=args.out_date,
        update_portal=not args.no_portal,
    )
