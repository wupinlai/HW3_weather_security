# CWA API 金鑰與秘密管理審查報告（Lab 14）

> [!NOTE]
> 本審查**僅唯讀檢視** [README.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/README.md)、[.env.example](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/.env.example)、[.gitignore](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/.gitignore)、[DESIGN.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/DESIGN.md)、[fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py) 與 [public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js)。**嚴格遵守操作邊界：未讀取 `.env` 或任何真實金鑰。**

---

## 1. 信任邊界與秘密管理責任表

```text
[瀏覽器前端 (public/app.js)] ──(無金鑰，僅讀 weather.json)──▶ [靜態託管]
[本機 / 排程 (fetch_weather.py)] ◀──讀取── [.env / Secrets (CWA_API_KEY)] ──▶ [CWA API]
```

| 檔案 / 位置 | 用途 | 安全規則 | 審查狀態 |
| :--- | :--- | :--- | :--- |
| [.env.example](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/.env.example) | 公開範本 | 僅含佔位文字（假值） | 已確認符合 |
| `.env` | 本機設定 | 不讀取真實值、不提交至 Git | 不讀取（已排除版控） |
| [.gitignore](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/.gitignore) | 版控忽略規則 | 排除 `.env` 與本地資料庫 | 已確認符合（可補強變體） |
| [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py) | 載入設定與呼叫 API | 不硬編碼金鑰 | 已確認無硬編碼（日誌須注意遮罩） |
| 日誌與報告 | 執行與審查證據 | 遮蔽敏感資料 | 需補充日誌遮罩規範 |
| [public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js) | 前端顯示天氣 | 不包含任何秘密或金鑰 | 已確認符合 |

---

## 2. 已確認（Confirmed — 具檔案與行號證據）

1. **範本僅含佔位文字**：[.env.example](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/.env.example#L1-L4) 僅包含 `CWA_API_KEY=YOUR_CWA_API_KEY_HERE` 與公開 API 網址，無真實金鑰。
2. **版控忽略規則已配置**：[.gitignore](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/.gitignore#L1-L6) 明確列出 `.env`、`data/weather.db` 與 `*.db`。
3. **文件規範金鑰隔離**：[README.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/README.md#L37) 與 [DESIGN.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/DESIGN.md#L129-L131) 均明訂 API 金鑰透過 `.env` 管理，嚴格禁止寫死於前端或 Commit 至 Git。
4. **程式碼透過環境變數載入**：[fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L30-L45) 使用 `load_dotenv()` 與 `os.getenv("CWA_API_KEY", "")` 讀取金鑰，無硬編碼真實金鑰；且無金鑰或佔位符時自動回退模擬資料（[L120-L122](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L120-L122)）。
5. **前端不含秘密**：[public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js) 僅載入 `public/data/weather.json`，未接觸或儲存 `CWA_API_KEY`。

---

## 3. 待確認（Pending Verification）

1. **Git 歷史紀錄**：尚未檢查過去 Commit 歷史是否曾誤提交 `.env` 或測試金鑰。
2. **GitHub Actions Secrets 設定**：尚未讀取 `.github/workflows/weather_cron.yml`，無法確認排程工作流如何注入 `CWA_API_KEY` 及是否將金鑰遮罩。
3. **Vercel 環境變數邊界**：[DESIGN.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/DESIGN.md#L132) 與 [README.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/README.md#L148) 提到可在 Vercel 設定 `CWA_API_KEY`，但目前 Vercel 僅託管靜態 `public/`，需確認該金鑰是否實際上僅需設於 GitHub Actions Secrets。
4. **CWA API 認證方式**：需確認中央氣象署 API 是否支援改以 HTTP Header 傳遞 `Authorization`，而非透過 URL Query Parameter（`params={"Authorization": API_KEY}`，見 [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L128-L131)）。

---

## 4. 改善建議（Recommendations）

1. **日誌敏感參數遮罩（Redact）**：[fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L145) 與 [L189](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L189) 直接記錄例外 `{e}`，若例外訊息含完整請求 URL，可能將 Query 中的 `Authorization` 金鑰寫入日誌；建議先進行 URL 參數遮罩後再寫入日誌。
2. **補強 `.gitignore` 變體規則**：建議將 `.gitignore` 擴充為排除 `.env.*` 並明確保留 `!.env.example`，避免 `.env.local` 或 `.env.production` 誤入版控。
3. **釐清設計文件環境邊界**：更新 `DESIGN.md` 與 `README.md`，明確區分「資料擷取端（本機／GitHub Actions 需要 `CWA_API_KEY`）」與「靜態託管端（Vercel 不需要 `CWA_API_KEY`）」。
4. **建立金鑰輪替與洩漏應變規範**：明訂定期輪替週期，以及一旦懷疑金鑰外洩時的「立即撤銷舊金鑰 → 重新核發 → 更新 Secrets」標準作業程序。

---

## 5. 關鍵問題解答

1. **`.gitignore` 能保護已提交的秘密嗎？**  
   **不能。** `.gitignore` 僅對「尚未被 Git 追蹤（Untracked）」的檔案有效；一旦 `.env` 或金鑰曾經被 `git add` 並 `commit`，即使事後加入 `.gitignore`，該秘密仍會留在 Git 追蹤與歷史紀錄中，必須立即撤銷／輪替金鑰並清理 Git 歷史。
2. **為何前端不能保存後端金鑰？**  
   所有送往瀏覽器的 HTML、CSS、JavaScript 與網路請求對使用者都是完全透明的（透過 DevTools 即可檢視），任何放在前端的金鑰都等同於公開洩漏，容易遭濫用或超額呼叫。
3. **如何保留證據又不揭露秘密？**  
   在日誌與審查報告中只記錄**執行時間、資料來源狀態（真實／模擬）、`event_id`、驗證結果與寫入筆數**，並對所有可能含金鑰的 URL Query、Header 或例外字串執行固定遮罩（例如 `Authorization=***`）。

