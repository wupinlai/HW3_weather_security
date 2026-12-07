# 系統架構與資料流（Architecture）

> [!NOTE]
> 本架構說明完全依據 [Lesson-2/README.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/README.md)、[Lesson-2/plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/plan.md)、[Lesson-2/fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py) 與 [Lesson-2/public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js) 之唯讀分析結果整理。

---

## 1. 系統分層與模組責任

| 層級 | 實際檔案 | 核心責任 |
| :--- | :--- | :--- |
| **排程自動化層** | `.github/workflows/weather_cron.yml`（依 `README.md`） | 每 6 小時定時觸發資料擷取腳本更新快取。 |
| **資料擷取與轉存層** | [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py) | 讀取環境變數 `CWA_API_KEY`（未讀取真實 `.env`）；呼叫 CWA `F-C0032-001`（36 小時預報）與 `W-C0033-001`（警特報），無金鑰或失敗時自動回退為 22 縣市模擬資料；寫入 SQLite 並匯出 JSON。 |
| **資料儲存層** | `data/weather.db`（`TemperatureForecasts` 表） | 儲存各縣市多時段預報歷史紀錄（`region_name`, `start_time`, `end_time`, `min_t`, `max_t`, `pop`, `wx`, `ci`, `created_at`）。 |
| **靜態快取層** | `data/weather.json`、`public/data/weather.json` | 匯出含 `metadata`（時段標籤、更新時間）、`warnings`（警特報）與 `data`（22 縣市座標與預報）之標準 JSON。 |
| **Web GIS 前端層** | [public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js)、`public/index.html`、`public/style.css` | 非同步 `fetch` 載入 `public/data/weather.json`，透過 Leaflet.js 1.9.4 + OpenStreetMap 底圖渲染 22 縣市氣泡標籤、三時段切換、分區篩選、搜尋與警特報 Modal。 |
| **靜態託管層** | [vercel.json](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/vercel.json) | 設定 `cleanUrls: true` 與 `trailingSlash: false`，由 Vercel CDN 部署 `public/` 靜態資源。 |

---

## 2. 實際資料流（Data Flow）

```mermaid
flowchart TD
    Cron["GitHub Actions 排程<br/>(每 6 小時)"] -->|執行| Fetch["fetch_weather.py"]
    Env[".env / 環境變數<br/>(CWA_API_KEY, CWA_API_URL)"] -.->|讀取設定| Fetch
    CWA["中央氣象署 OpenData API<br/>F-C0032-001 / W-C0033-001"] -->|JSON 回應| Fetch
    Fetch -->|無金鑰或失敗時回退| Mock["generate_mock_data()<br/>22 縣市模擬資料"]
    Fetch -->|INSERT| DB[("SQLite<br/>data/weather.db")]
    Fetch -->|export_json()| JSON["public/data/weather.json<br/>data/weather.json"]
    JSON -->|非同步 fetch| App["public/app.js<br/>(Leaflet.js Web GIS)"]
    App -->|渲染| UI["互動地圖氣泡 / 抽屜卡 / 警特報 Modal"]
```

---

## 3. 與教材提示詞預期架構之差異（已確認事實）
- **無 `app/database.py` 與 `app/main.py`**：目前 `Lesson-2/` 為「離線腳本產出靜態 JSON + Vercel 靜態前端」架構，並無 Flask 後端伺服器。
- **資料庫與邏輯合併**：原本在 Flask 專案中常見的 `database.py` 建表／寫入與 `cwa.py` API 擷取邏輯，在目前專案皆集中於 [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py)。

