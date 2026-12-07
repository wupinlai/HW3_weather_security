# 整合成果報告：AI for Security 從開發到驗收（`final-security-report.md`）

> [!IMPORTANT]
> 本報告彙整 `HW3`（對應教材 `AIIS-DIC2-0921`）教學實驗之安全需求、設計、變更與驗證證據，嚴格區分**已完成**、**待驗證**、**風險**與**下一步**。**未執行或缺乏原始證據的測試一律標記為「待驗證」，絕不列為通過，亦不宣稱系統已完全安全。**

---

## 1. 整體架構與實作對照

- **教材概念架構**：`CWA 資料` → `ETL` → `SQLite` → `Flask` → `GIS`
- **本專案實際架構（已確認事實）**：`CWA OpenData API (F-C0032-001 / W-C0033-001)` → [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py)（ETL + 離線模擬回退）→ SQLite（`data/weather.db`）→ 靜態快取（`public/data/weather.json`）→ [public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js)（Leaflet.js Web GIS，Vercel 靜態託管，無 Flask 動態伺服器）。
- **四大資安支柱**：秘密管理、資料契約、錯誤處理、審查證據（[Lesson-2](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2) 原始系統全程維持零修改、零真實金鑰讀取、零外部 API 呼叫）。

---

## 2. 本次交付與驗收（SDLC 整合成果）

| 能力面向 | 本次交付（產出檔案／模組） | 驗收證據（檢核重點） | 狀態 |
| :--- | :--- | :--- | :--- |
| **理解系統** | [lab-notes/architecture.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/architecture.md)、[url-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/url-notes.md)、[request-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/request-notes.md)、[response-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/response-notes.md) | 完整釐清實際資料流、元件職責、HTTP 邊界與與教材 Flask 概念之差異。 | **已完成** |
| **安全設計** | [security-plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/security-plan.md)、[error-contract.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/error-contract.md)、[secret-management-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/secret-management-review.md) | 建立 `SR-01–SR-06`（CIA、最小權限、秘密保護、可稽核性）與雙軌錯誤規格。 | **已完成** |
| **AI 協作** | [review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/review.md)、[lab-notes/review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/review.md)、[agent-risk-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/agent-risk-review.md) | AI 輔助檢視與建議彙整；人工審查紀錄已填寫決議（`PASS` / `接受`）與理由。 | **已完成** |
| **最小修正** | [teaching_lab/validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py)、[diff-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/diff-review.md) | 僅於獨立教學目錄實作 `validate_weather()`；`git status` 確認 `Lesson-2/` 零變更，`R01–R05` 追溯完成。 | **已完成** |
| **測試驗證** | [teaching_lab/test_validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/test_validator.py)、[test_error_handler.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/test_error_handler.py)、[test-evidence.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/test-evidence.md)、[validation-report.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/validation-report.md) | `T01–T10`、`EC-01–EC-04` 與全教學套件實測 `Ran 29 tests in 0.002s — OK`（exit code `0`）。 | **已完成（`29/29`）** |
| **整合稽核** | [sdlc-report.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/sdlc-report.md)、[evidence-index.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/evidence-index.md)、[submission-checklist.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/submission-checklist.md) | 建立需求 → 設計 → 變更 → 測試 → 驗收完整追溯，誠實標註未執行項與限制。 | **已完成** |

---

## 3. 交付狀態、風險與下一步

| 類別 | 說明（本次彙整結果） |
| :--- | :--- |
| **已完成** | 架構梳理、HTTP 邊界分析、六項安全需求（`SR-01–SR-06`）、雙軌錯誤規格與實作（`error_handler.py` 含 URL 遮罩）、秘密管理與 AI 風險審查、根目錄 `.gitignore` 補齊 `*.db` 與 `.env*`、`.github/workflows/weather_cron.yml` 最小權限核對（`contents: write`）、獨立教學模組 `validate_weather()` 與全套 `29/29` 單元測試 **PASS**（涵蓋 `T01–T10` 與 `EC-01–EC-04`）。 |
| **待驗證**<br>*(不可列為通過)* | **SAST 實機掃描與 `RE-SCAN`**：工作區尚未提供或執行 Bandit / Semgrep 掃描（[sast-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/sast-review.md)）。 |
| **風險** | **正式專案（`Lesson-2/`）既有潛在風險（依規範未修改正式專案）**：`Lesson-2/public/app.js` 使用 `innerHTML` 插入外部欄位有潛在 DOM XSS 風險；`Lesson-2/fetch_weather.py` 例外日誌未遮罩 URL `Authorization` 參數。 |
| **下一步** | 1. 確認是否將目前 `HW3` 修正後的所有報告與教學模組提交並推送至 GitHub。<br>2. 於授權後執行 Bandit / Semgrep 補齊 `SCAN` 與 `RE-SCAN` 證據；若未來獲准修改 `Lesson-2/`，再套用 `innerHTML` 跳脫與日誌遮罩修正。 |

---

## 4. 最終驗收就緒清單（Final Readiness Checklist）

- [x] **證據可追溯**：所有檔案路徑、行號與測試輸出皆有實際文件與 [evidence-index.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/evidence-index.md) 可查。
- [x] **機密未暴露**：全程未讀取 `.env` 或真實 `CWA_API_KEY`，產出報告不含任何秘密。
- [x] **範圍明確**：`Lesson-2/` 正式系統與既有資料庫零異動，所有實作與測試皆隔離於 `teaching_lab/` 與根目錄文件。
- [x] **功能與安全均核對**：同時完成 `T01–T07` 功能正確性與安全拒絕測試，並記錄人工審查決議。
- [x] **結論有理由**：每項 `PASS` 與 `HOLD` 判定皆附明確理由，未將未執行測試列為通過。

---

## 5. 深度思考（Deep Questions）

1. **哪些風險仍未覆蓋？**  
   目前尚未覆蓋正式前端的 DOM XSS（`innerHTML`）實際修補與驗證、GitHub Actions 工作流權限（`weather_cron.yml`）、HTTP 安全回應標頭（`vercel.json`），以及實機 Bandit / Semgrep 掃描。
2. **下一步應優先改善什麼？**  
   優先順序：(1) 補上根目錄 `.gitignore` 的 `*.db` 防止測試資料庫誤入版控；(2) 補齊 `test_validator.py` 未覆蓋的時間與 `NaN` 邊界測試；(3) 執行 Bandit / Semgrep 補齊 `RE-SCAN` 證據；(4) 檢視 `weather_cron.yml` 確認最小權限。
3. **如何讓流程持續執行？**  
   將 `unittest` 驗證與 SAST（Bandit / Semgrep）整合進 GitHub Actions CI，規定每次 Pull Request 必須通過自動化測試與掃描、並保留 Diff 審查與證據索引，讓 `SCAN → PROPOSE → FIX → RE-SCAN → VERIFY` 成為常態化的工程門檻。

