# 安全需求與驗收計畫（Lab 08：AI-assisted Secure SDLC）

> [!NOTE]
> 本文件依據 TryHackMe HTTP 學習筆記（[url-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/url-notes.md)、[request-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/request-notes.md)、[response-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/response-notes.md)）與專案架構及審查文件（[architecture.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/architecture.md)、[security-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/security-review.md)、[README.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/README.md)、[DESIGN.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/DESIGN.md)）整理。**全程未執行任何網路操作，產出後等待人工審查。**

---

## 1. 信任邊界與 CIA 控制對照總覽

```text
[瀏覽器 (不可信輸入)] ──HTTP──▶ [靜態託管 / 概念後端邊界] ──▶ [fetch_weather.py / SQLite] ──▶ [GIS 回應 (weather.json)]
```

| 安全目標 | 關鍵問題 | 防禦需求 | 對應驗收證據 |
| :--- | :--- | :--- | :--- |
| **1. 機密性 (C)** | 資料是否必要？ | 最小回傳欄位（Minimize Response Fields） | 回應規格（JSON 輸出清單 / 安全標頭） |
| **2. 完整性 (I)** | 型態是否正確？ | 明確資料契約（Schema & 型態／邊界驗證） | Schema 文件（SQLite & JSON 契約） |
| **3. 可用性 (A)** | 錯誤時如何恢復？ | 可理解的錯誤處理與離線回退 | 錯誤規格（狀態碼與日誌規範） |
| **4. 最小權限** | 誰可更新資料？ | 按角色與 HTTP Method 授權 | 權限矩陣（前端唯讀 vs 排程寫入） |
| **5. 秘密保護** | 金鑰應放何處？ | 伺服器端／環境變數保管，不進版控與前端 | 設定規範（`.env` / `.gitignore` / Secrets） |
| **6. 可稽核性** | 如何證明結果？ | 記錄必要事件且不洩漏敏感資料 | 紀錄規格（執行日誌與審查紀錄） |

---

## 2. 六項可驗收安全需求（需求 → 控制 → 驗收 → 證據）

### SR-01｜機密性（Confidentiality）：最小回傳欄位
- **目的**：確保前端與 API 僅回傳 GIS 地圖展示所需的公開氣象資料，不暴露內部路徑、資料庫結構或敏感資訊。
- **設計控制**：
  - `export_json()` 僅輸出 `metadata`、`warnings`、`data` 三個公開區塊，不包含本機檔案路徑或 API Key。
  - 若未來擴充動態 API，回應標頭應加上 `X-Content-Type-Options: nosniff` 等安全標頭。
- **驗收條件**：
  1. 檢視 `public/data/weather.json` 輸出結構，確認僅包含預報欄位與公開座標，無 `db_path`、環境變數或金鑰欄位。
  2. 回應規格文件明確列出允許回傳欄位白名單。
- **證據來源**：
  - [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L396-L412)
  - [response-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/response-notes.md)
  - [security-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/security-review.md)
- **待確認事項**：是否在 [vercel.json](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/vercel.json) 補齊靜態回應安全標頭（`headers` 區塊）？

---

### SR-02｜完整性（Integrity）：明確資料契約與輸入驗證
- **目的**：確保從 CWA API 或教學樣本寫入 SQLite、再匯出給前端渲染的資料型態正確，並防止 SQL Injection 與 XSS。
- **設計控制**：
  - 寫入 SQLite 必須使用參數化查詢（`?` 佔位符），不可拼接 SQL 字串。
  - 建立明確資料契約：驗證 `min_t`/`max_t` 為浮點數且 `min_t <= max_t`、`pop` 為 `0–100` 整數、縣市名稱對照 `TAIWAN_COUNTIES`。
  - 前端渲染外部字串時避免未經跳脫的 `innerHTML` 插入，改用 `textContent` 或 HTML Escape。
- **驗收條件**：
  1. 具備 SQLite 與 `weather.json` 的 Schema 文件，涵蓋型態與值域限制。
  2. 離線驗證腳本（如 [load_sample.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/load_sample.py)）能攔截型態或範圍異常的樣本。
- **證據來源**：
  - [DESIGN.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/DESIGN.md#L65-L98)
  - [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L281-L318)
  - [public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js#L203-L213)
  - [request-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/request-notes.md)
- **待確認事項**：是否補齊 `weather.json` 正式 JSON Schema 文件，並將 `public/app.js` 的 `innerHTML` 改為安全渲染？

---

### SR-03｜可用性（Availability）：可理解的錯誤處理與離線回退
- **目的**：當外部 CWA API 異常、逾時或無金鑰時，系統仍能穩定提供服務，同時避免將內部錯誤細節暴露給前端使用者。
- **設計控制**：
  - 外部請求設定 `timeout` 並以 `try...except` 攔截例外，失敗時自動切換至 `generate_mock_data()`（`is_mock: true`）維持展示。
  - 若未來加入動態 API，依錯誤類型正確回傳 `400` / `404` / `500` 及統一簡潔錯誤訊息，不回傳 Stack Trace。
- **驗收條件**：
  1. 錯誤處理規格文件定義「API 失敗回退行為」與「HTTP 狀態碼對應表（`200`/`400`/`404`/`500`）」。
  2. 離線模式（無金鑰）下系統仍可產出完整 22 縣市預報結構。
- **證據來源**：
  - [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L118-L146)
  - [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L194-L250)
  - [response-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/response-notes.md)
- **待確認事項**：是否需要補充標準錯誤回應格式文件，並規定測試環境與正式環境的錯誤顯示差異？

---

### SR-04｜最小權限（Least Privilege）：按角色與 Method 授權
- **目的**：確保只有授權的自動化排程或維護者能更新預報資料與資料庫，一般瀏覽器訪客僅具備唯讀權限。
- **設計控制**：
  - 前端靜態託管僅允許 `GET` 讀取 `public/data/weather.json`，不開放任何寫入端點。
  - GitHub Actions 排程僅授予執行更新所需的最小 `GITHUB_TOKEN` 權限。
- **驗收條件**：
  1. 產出角色與權限矩陣（訪客瀏覽器：僅 `GET` 靜態資源；排程腳本：讀寫 `weather.db` 與更新 `weather.json`）。
  2. 確認前端程式碼與公開端點不含任何資料庫寫入或管理功能。
- **證據來源**：
  - [README.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/README.md#L39-L56)
  - [request-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/request-notes.md)
  - [security-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/security-review.md)
- **待確認事項**：`.github/workflows/weather_cron.yml` 目前設定的 `permissions` 範圍為何？（尚未讀取該檔，需人工確認）

---

### SR-05｜秘密保護（Secrets Protection）：金鑰伺服器端保管與版控隔離
- **目的**：防止 `CWA_API_KEY` 與本地資料庫因誤入 Git 版控、前端程式碼或執行日誌而外洩。
- **設計控制**：
  - 金鑰僅存於本機 `.env` 或排程環境變數（GitHub Actions Secrets），嚴禁寫入前端程式。
  - `.gitignore` 嚴格排除 `.env`、`data/weather.db` 與 `*.db`。
  - 例外日誌記錄前應遮罩 URL Query 中的 `Authorization` 參數。
- **驗收條件**：
  1. `.gitignore` 包含 `.env` 與 `*.db` 規則且 Git 追蹤清單中無真實金鑰與資料庫檔。
  2. 設定規範明確區分「資料擷取端（需 `CWA_API_KEY`）」與「靜態託管端（不需 `CWA_API_KEY`）」。
- **證據來源**：
  - [.gitignore](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/.gitignore#L1-L19)
  - [DESIGN.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/DESIGN.md#L127-L132)
  - [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L128-L146)
- **待確認事項**：是否修正 [DESIGN.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/DESIGN.md#L132) 中關於 Vercel 設定 `CWA_API_KEY` 的描述，並訂定金鑰輪替週期？

---

### SR-06｜可稽核性（Auditability）：記錄必要事件與驗證證據
- **目的**：確保每次資料擷取、寫入筆數、模式切換（真實 API vs 模擬回退）與安全審查皆有可追溯紀錄，以便問題追蹤與稽核。
- **設計控制**：
  - `fetch_weather.py` 使用標準 `logging` 記錄開始/結束時間、來源模式、寫入 SQLite 筆數與 JSON 輸出路徑（須遮罩敏感參數）。
  - 每次人工審查與離線驗證均留存 Markdown 審查紀錄（如 `lab-notes/review.md`）。
- **驗收條件**：
  1. 紀錄規格明確定義應記錄事件（執行時間、資料來源、`is_mock` 狀態、寫入筆數、錯誤摘要）與禁止記錄項目（API Key、完整憑證 URL）。
  2. 每次變更或審查皆有可追溯之檔案與日期紀錄。
- **證據來源**：
  - [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L21-L27)
  - [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L322-L443)
  - [review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/review.md)
- **待確認事項**：執行日誌的保存期限與存放位置（僅標準輸出或寫入稽核檔）是否需另行規範？

---

## 3. 核心概念討論補充（5 分鐘小組討論要點）
1. **為何 `200 OK` 不代表安全？**  
   `200 OK` 僅代表請求成功回傳，不代表權限檢查通過、欄位已最小化或內容無惡意腳本（XSS）。
2. **合法使用者是否可讀取所有資料？**  
   **否**。仍須依最小權限原則與角色邊界限制可讀取的資源與欄位（例如一般前端使用者只應取得公開預報欄位，不應讀取管理介面、金鑰或系統日誌）。
3. **錯誤回應要兼顧哪些需求？**  
   須同時兼顧**可用性**（提供可理解的提示與降級回退方案）與**機密性**（不可洩漏 Stack Trace、SQL 語句、路徑或金鑰）。

---

## 4. 人工審查結論（等待審查）
- **目前狀態**：**等待人工審查（Pending Human Review）**
- **審查結論**：`[ ] 核准執行後續實作/驗證` / `[ ] 需補充或修改`
- **審查人 / 日期**：`__________________ / YYYY-MM-DD`
- **審查意見**：

