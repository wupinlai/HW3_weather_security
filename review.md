# Agent 計畫審查紀錄（Lab 09：HTTP 安全控制與計畫審查）

> [!NOTE]
> 本審查依據 [security-plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/security-plan.md) 與 HTTP 學習筆記（[url-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/url-notes.md)、[request-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/request-notes.md)、[response-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/response-notes.md)）進行逐項核對，重點檢視**控制是否有效、需求是否可驗收、證據是否充分**。本文件產出後**等待學生最終決議**。

---

## 1. 逐項審查表（CIA、最小權限與資料最小化）

| 需求編號 | 審查面向（CIA / 原則） | 證據來源 | 建議初評（附理由） | 預期改善 | 待確認事項 | 驗收標準 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-01** | 機密性 (C) / 資料最小化<br>*(對應 Response)* | - [security-plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/security-plan.md) SR-01<br>- [response-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/response-notes.md)<br>- [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L396-L412) | **REVISE（補充規格）**<br>理由：已確認輸出僅含公開預報欄位，但缺乏 HTTP 安全標頭（如 `X-Content-Type-Options`）與正式回應欄位白名單文件。 | 於 `vercel.json` 補充安全標頭，並於設計文件明訂 JSON 允許回傳欄位白名單。 | 是否於 [vercel.json](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/vercel.json) 新增 `headers` 設定？ | `weather.json` 無內部路徑或金鑰，且安全回應標頭規格明確可查。 |
| **SR-02** | 完整性 (I)<br>*(對應 URL / JSON)* | - [security-plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/security-plan.md) SR-02<br>- [request-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/request-notes.md)<br>- [DESIGN.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/DESIGN.md#L65-L98)<br>- [public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js#L203-L213) | **REVISE（補充規格）**<br>理由：SQLite 寫入已參數化，但缺少 `weather.json` 值域 Schema 契約，且前端仍有 `innerHTML` 字串拼接風險。 | 補充 JSON Schema 值域契約（`min_t <= max_t`、`0 <= pop <= 100`），並規範前端以 `textContent` 或跳脫函式渲染。 | 是否將 `public/app.js` 的 `innerHTML` 改為安全渲染並補齊 Schema 文件？ | 離線驗證腳本能攔截異常型態/範圍，且前端無未跳脫的外部字串插入。 |
| **SR-03** | 可用性 (A)<br>*(對應 Status Code)* | - [security-plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/security-plan.md) SR-03<br>- [response-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/response-notes.md)<br>- [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L118-L146) | **REVISE（補充規格）**<br>理由：具備無金鑰／連線失敗回退模擬資料機制，但缺少 `400`/`404`/`500` 統一錯誤規格與日誌遮罩規範。 | 制定標準錯誤回應規格，並規定錯誤日誌須遮罩 `Authorization` 參數。 | 是否需針對未來可能新增的動態 API 補齊錯誤狀態碼規格？ | 離線回退測試通過，且錯誤文件明確區分用戶提示與內部日誌。 |
| **SR-04** | 最小權限<br>*(對應 Method)* | - [security-plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/security-plan.md) SR-04<br>- [request-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/request-notes.md)<br>- [README.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/README.md#L39-L56) | **HOLD（資訊不足）**<br>理由：已知前端僅能靜態 `GET`，但尚未檢視 `.github/workflows/weather_cron.yml` 之 `permissions` 設定，無法確認排程最小權限。 | 檢視 `weather_cron.yml` 並補齊「角色 × HTTP Method／檔案權限」矩陣。 | `.github/workflows/weather_cron.yml` 目前的 `GITHUB_TOKEN` 權限為何？ | 權限矩陣完整且已驗證排程僅具備必要之最小權限。 |
| **SR-05** | 秘密保護 / 機密性 (C)<br>*(對應 Headers / 環境設定)* | - [security-plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/security-plan.md) SR-05<br>- [.gitignore](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/.gitignore#L1-L19)<br>- [DESIGN.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/DESIGN.md#L127-L132) | **REVISE（補充規格）**<br>理由：`.gitignore` 已正確排除 `.env` 與 `*.db`，但 `DESIGN.md` 對 Vercel 是否需要 `CWA_API_KEY` 描述容易混淆。 | 修正 `DESIGN.md` 釐清金鑰僅存於擷取端（本機／GitHub Secrets），並補充金鑰輪替原則。 | 是否修正 `DESIGN.md` 第 132 行並訂定金鑰輪替週期？ | 版控無秘密資料，且設定規範明確區分排程端與靜態託管端。 |
| **SR-06** | 可稽核性<br>*(對應事件與日誌)* | - [security-plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/security-plan.md) SR-06<br>- [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L21-L27) | **PASS（證據充分，可再強化）**<br>理由：`fetch_weather.py` 已具備結構化 `logging` 記錄來源與寫入筆數，且各階段審查皆有 Markdown 紀錄。 | 可補充「禁止寫入日誌之敏感欄位清單」與日誌保留規範。 | 執行日誌是否需設定保存期限或集中歸檔？ | 每次擷取與審查皆有可追溯紀錄，且日誌不含金鑰。 |

---

## 2. 深入思考題參考解析

1. **HTTPS 能保證資料正確嗎？**  
   **不能。** HTTPS（TLS）只保證傳輸過程中的**機密性與傳輸完整性**（防竊聽與防中間人竄改），但無法保證資料來源或輸入內容本身正確；若前端送出錯誤或惡意參數，或後端資料庫本身資料有誤，HTTPS 仍會「加密地傳輸錯誤資料」。
2. **GET 是否必然安全？**  
   **否。** 雖然 HTTP 規範定義 `GET` 應只用於讀取且不應改變伺服器狀態，但實務上仍可能不安全：例如開發者誤在 `GET` 路由執行刪除／修改、將敏感資訊（如 API Key 或個資）放在 URL Query String 導致殘留於瀏覽器歷史與伺服器日誌，或對 `GET` 參數未驗證而觸發 SQLi / XSS。
3. **認證（Authentication）與授權（Authorization）差在哪？**  
   - **認證（AuthN）**：驗證「你是誰」（例如帳號密碼、API Key、Token 驗證）。  
   - **授權（AuthZ）**：驗證「你能做什麼」（例如已認證的使用者只能 `GET` 自己的資料，不能 `POST`/`DELETE` 他人資料或管理後台）。
4. **缺少證據能判定安全嗎？**  
   **不能。** 在安全審查中，未經檢視的檔案、未確認的權限設定或未驗證的控制措施，應判定為 **HOLD（資訊不足）** 或 **待確認**，絕不可因「沒看到漏洞」或「看起來正常」就假定系統安全。

---

## 3. 學生審查決議（已記錄）

- **最終審查決議**：`[x] PASS` / `[ ] REVISE` / `[ ] HOLD`
- **決議理由**：使用者／學生確認審查通過（`pass`）。
- **審查人 / 日期**：`學生 / 2026-12-07`

