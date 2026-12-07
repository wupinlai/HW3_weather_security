# 安全程式碼審查報告（Lab 07：從 TryHackMe 知識到安全審查）

> [!NOTE]
> 本報告以 TryHackMe *Web Application Basics*（Task 3–8：URL、HTTP Method、Headers、Status Code、JSON）為背景，**僅透過唯讀檢視** [README.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/README.md)、[plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/plan.md)、[DESIGN.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/DESIGN.md)、[.gitignore](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/.gitignore)、[vercel.json](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/vercel.json)、[fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py) 與 [public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js) 產出。**未發送任何網路請求、未讀取真實金鑰、亦未修改任何原始程式。**

---

## 1. 五類安全需求審查總表

| 檢查項目 | 現有防禦措施 | 缺少的規格 | 證據來源（可追溯） | 判斷 | 改善建議 / 待確認事項 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. 輸入驗證**<br>*(對應 URL / JSON)* | 1. 寫入 SQLite 使用參數化查詢（`?` 佔位符），避免 SQL Injection。<br>2. 解析 CWA JSON 時以 `float()`、`isdigit()`/`int()` 轉型，並以 `TAIWAN_COUNTIES` 對照縣市別名。<br>3. 前端以 `??` 空值合併處理缺漏欄位。 | 1. 設計文件未規範數值邊界（如 `min_t <= max_t`、`0 <= pop <= 100`）。<br>2. 未規範前端 `innerHTML` 插入外部／JSON 字串（`wx`、`title`、`description`、`affected_counties`）的 HTML 跳脫與 XSS 防護。<br>3. 未定義未來若加入搜尋參數或 API 查詢時的輸入長度與白名單規則。 | - [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L281-L283)<br>- [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L305-L318)<br>- [public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js#L203-L213)<br>- [public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js#L432-L447) | **待確認** | **建議**：補充 JSON 值域檢查（溫度與降雨機率範圍），並將前端 `innerHTML` 改用 `textContent` 或經過 HTML Escape 處理。<br>**待確認**：未來是否會新增動態搜尋 API 或 URL 參數？ |
| **2. 權限**<br>*(對應 HTTP Method)* | 1. 現有架構為 Vercel 靜態託管，瀏覽器端僅能透過 `GET` 讀取靜態資源（`public/data/weather.json`），無寫入資料庫的公開端點。<br>2. 資料寫入僅限本機或排程執行 `fetch_weather.py`。 | 1. `README.md`、`plan.md`、`DESIGN.md` 未定義 GitHub Actions 工作流（`weather_cron.yml`）的 `GITHUB_TOKEN` 最小權限原則。<br>2. 未規範若未來改為動態後端時各端點的 HTTP Method 白名單與授權機制。 | - [README.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/README.md#L39-L56)<br>- [DESIGN.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/DESIGN.md#L59-L61)<br>- [vercel.json](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/vercel.json#L1-L4) | **待確認** | **建議**：於設計文件明訂靜態端點僅開放唯讀 `GET`，並為 GitHub Actions 設定最小 `permissions`。<br>**待確認**：`weather_cron.yml` 目前設定的權限範圍為何？（本次未讀取該 workflow 檔，不假定其設定） |
| **3. 回應格式**<br>*(對應 Headers / JSON)* | 1. `DESIGN.md` 已定義 SQLite `TemperatureForecasts` 10 欄位型態。<br>2. `export_json()` 輸出結構固定（`metadata`、`warnings`、`data`），未夾帶資料庫路徑或金鑰。 | 1. 未定義 HTTP 安全回應標頭規格（如 `X-Content-Type-Options: nosniff`、`Content-Security-Policy`、`Referrer-Policy`）。<br>2. 缺少正式的 `weather.json` JSON Schema 契約文件與 `Content-Type` 規範。 | - [DESIGN.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/DESIGN.md#L65-L98)<br>- [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L396-L412)<br>- [vercel.json](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/vercel.json#L1-L4) | **待確認** | **建議**：在 `vercel.json` 補充安全回應標頭（`headers` 區塊），並於 `DESIGN.md` 補上 `weather.json` 的 JSON Schema 契約。<br>**待確認**：Vercel 平台是否已於外部設定預設安全標頭？ |
| **4. 錯誤處理**<br>*(對應 Status Code)* | 1. `fetch_weather.py` 使用 `try...except` 攔截 CWA API 請求例外，失敗時自動回退為模擬數據（`generate_mock_data()`）或空警特報清單，確保展示不中斷。 | 1. `README.md`、`plan.md`、`DESIGN.md` 皆未定義錯誤處理與 HTTP 狀態碼（`400`、`404`、`500`）規格。<br>2. `fetch_weather.py` 直接記錄完整例外 `{e}`，若 `requests` 例外訊息含請求 URL（因 `Authorization` 位於 query `params`），可能將金鑰寫入執行日誌。 | - [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L128-L146)<br>- [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L165-L190)<br>- [plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/plan.md#L1-L8) | **待確認** | **建議**：於日誌紀錄前遮罩（redact）URL 中的 `Authorization` 參數；於設計文件補充統一錯誤格式與狀態碼規範。<br>**待確認**：GitHub Actions 執行日誌目前是否為公開可見？ |
| **5. 敏感資訊**<br>*(對應金鑰隔離 / 版控)* | 1. `README.md` 與 `DESIGN.md` 規定金鑰以 `.env` 隔離，禁止寫死於前端或 Commit。<br>2. `.gitignore` 已排除 `.env`、`data/weather.db` 與 `*.db`。<br>3. 前端 `public/app.js` 不含任何 API 金鑰。 | 1. `DESIGN.md` 提到於 Vercel 設定 `CWA_API_KEY`，但靜態前端部署並不需要該金鑰，文件未釐清「排程（GitHub Actions）vs 託管（Vercel）」的金鑰配置邊界。<br>2. 缺少金鑰輪替（Key Rotation）與誤觸洩漏之應變流程。 | - [README.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/README.md#L36-L37)<br>- [DESIGN.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/DESIGN.md#L127-L132)<br>- [.gitignore](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/.gitignore#L1-L6) | **待確認** | **建議**：釐清並修正 `DESIGN.md` 中關於 Vercel 環境變數的說明，僅在執行 `fetch_weather.py` 的環境保留 `CWA_API_KEY`，並評估改以 Header 傳遞金鑰（若 CWA 支援）。<br>**待確認**：是否已設定定期金鑰輪替機制？ |

---

## 2. 深度思考（Lab 07 核心問題回應）

### Q1：HTTP `200` 是否代表安全？
**否。** `HTTP 200 OK` 僅代表伺服器成功處理該次請求並回傳了內容，並不代表系統安全，原因包含：
1. **可能回傳不該揭露的資料**：即使權限控制失效（Broken Access Control），伺服器仍可能以 `200 OK` 回傳敏感資料或內部設定。
2. **內容可能未經消毒或驗證**：回應為 `200 OK` 的 JSON 若包含未經轉義的惡意字串，前端以 `innerHTML` 渲染時仍可能觸發 XSS。
3. **錯誤也可能被包裝為 200**：部分實作會在發生業務錯誤或例外時仍回傳 `200 OK` 並夾帶錯誤訊息或堆疊資訊。

### Q2：為何 AI 的安全審查建議必須有證據？
1. **避免幻覺與誤判**：若不要求可追溯證據（具體檔案路徑、行號、設計文件段落），AI 容易假定不存在的路由、架構或漏洞（例如將本專案誤判為使用 Flask 動態伺服器）。
2. **確保可驗證與可稽核**：每一項防禦措施或缺少的規格都必須對應到實際檔案內容；對於未檢視的檔案（如本次未讀取 `.env` 或 GitHub Actions workflow 細節），必須誠實標註「待確認」，才能讓工程團隊據以複核與追蹤改善。

