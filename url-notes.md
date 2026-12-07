# 教學 URL 解析與系統資料流對照筆記

> [!NOTE]
> 本筆記依據目前專案的 [README.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/README.md)、[vercel.json](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/vercel.json)、[fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py) 與 [public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js) 整理，並明確區分**已確認事實**與**教學示例**。

---

## 1. 目標教學 URL 逐段拆解

目標 URL：`https://lesson-2-taiwan-weather.vercel.app/?utm_source=gemini`

| 組成部分 | 內容 | 說明（已確認事實 / 通用規格） |
| :--- | :--- | :--- |
| **協定 (Scheme / Protocol)** | `https` | 使用 TLS 加密傳輸的超文本傳輸安全協定（`HTTPS`），保護瀏覽器與伺服器之間的傳輸內容。 |
| **主機 (Host)** | `lesson-2-taiwan-weather.vercel.app` | 部署於 Vercel 平台之子網域主機名稱（`*.vercel.app`）。 |
| **路徑 (Path)** | `/` | 網站根路徑，請求預設首頁資源。 |
| **查詢字串 (Query String)** | `?utm_source=gemini` | 以 `?` 起始的鍵值對參數，供前端或流量分析識別來源。 |
| ↳ **參數名稱 (Key)** | `utm_source` | 標準 UTM 行銷／流量來源追蹤參數名稱。 |
| ↳ **參數值 (Value)** | `gemini` | 標示此連結的流量來源為 `gemini`。 |

---

## 2. 依 README 說明對應現有專案與 GIS 資料流（已確認事實）

根據 [README.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/README.md) 與專案程式碼，可確認以下事實：

1. **本專案目前未使用 Flask（已確認事實）**
   - [README.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/README.md#L93-L100) 的技術堆疊為：`Python 3.10+ (requests, python-dotenv)` + `SQLite 3` + `JSON` + `Leaflet.js 1.9.4` + `GitHub Actions` + `Vercel` 靜態託管。
   - 後端並無 Flask Web 伺服器；資料更新是透過 [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py)（本機執行或由 GitHub Actions 每 6 小時排程執行）向中央氣象署 API（`F-C0032-001`、`W-C0033-001`）抓資料，寫入 `data/weather.db`，並匯出靜態快取 `public/data/weather.json`。

2. **各 URL 區段在現有 Vercel + GIS 架構中的對應（已確認事實）**
   - **`https://lesson-2-taiwan-weather.vercel.app`**：對應 [README.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/README.md#L70-L87) 所述的 **Vercel CDN 靜態託管**，以 `public/` 為部署根目錄（搭配 [vercel.json](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/vercel.json) 的 `cleanUrls: true`、`trailingSlash: false`）。
   - **路徑 `/`**：回傳 `public/index.html`，載入 `public/style.css` 與 [public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js)。
   - **GIS 資料流**：瀏覽器執行 [public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js) 後，非同步 `fetch` 讀取靜態快取 `public/data/weather.json`，再由 **Leaflet.js 1.9.4** 搭配 OpenStreetMap 底圖渲染全台 22 縣市氣泡標籤、時段切換、分區篩選、搜尋與警特報 Modal。
   - **`?utm_source=gemini`**：在目前純靜態架構中不參與 `fetch_weather.py` → `weather.db` → `weather.json` 的氣象資料流，僅存在於瀏覽器網址列或平台存取紀錄中。

---

## 3. 若對應至 Flask 後端架構之教學說明（教學示例）

若課程後續將本專案由「純靜態 JSON 託管」改寫為 **Flask 後端動態服務**，各區段對應關係如下（**以下皆為教學示例，非目前 `Lesson-2/` 實作**）：

- **協定與主機（`https://lesson-2-taiwan-weather.vercel.app`）**
  - 由平台（如 Vercel Serverless Functions 或反向代理）負責 HTTPS 憑證與連線終止，再將請求轉交 Flask WSGI 應用處理。
- **路徑（`/`）**
  - *示例*：對應 Flask 主路由 `@app.route("/")`，由後端函式回傳 GIS 地圖主頁（例如 `render_template("index.html")`）。
- **參數（`?utm_source=gemini`）**
  - *示例*：Flask 端可透過 `request.args.get("utm_source")` 讀取參數值 `"gemini"`，用於記錄訪客來源或顯示歡迎資訊。
  - *資安提醒*：任何來自 Query String 的參數皆屬於**不可信使用者輸入**，不可未經轉義直接寫入 HTML（防範 XSS）或拼接進 SQL 語句（防範 SQL Injection）。
- **GIS 資料流（Flask + Leaflet.js）**
  - *示例*：瀏覽器先透過 `/` 取得 GIS 頁面與 Leaflet.js 前端程式，隨後由前端 `fetch("/api/weather")` 向 Flask 資料端點請求 JSON；Flask 再從 SQLite（`weather.db`）或快取讀取 22 縣市預報資料回傳給 Leaflet 繪製地圖標記。

