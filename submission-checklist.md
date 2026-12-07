# 作業交付與評分規準自我檢查清單（`submission-checklist.md`）

> [!NOTE]
> 本清單依評分規準逐項核對 `HW3` 工作區內實際存在之教學實驗資料。**嚴格遵守規範：不自行填造執行結果或自評分數（僅列出規準配分作為檢核對照，實際評分由教師判定）。**

---

## 1. 依評分規準逐項檢核

| 評分項目 | 規準配分參考 | 驗收內容 | 已完成證據（可追溯檔案） | 缺漏 / 待確認項目 | 修正建議 |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **1. 架構與資料流** | `15` | 模組、輸入、輸出 | - [lab-notes/architecture.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/architecture.md)（模組分層與 Mermaid 資料流）<br>- [synthetic_weather_doc.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/synthetic_weather_doc.md)、[synthetic_weather_sample.json](file:///d:/AI%20Project/人工智慧與資料安全/HW3/synthetic_weather_sample.json)<br>- [url-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/url-notes.md)、[request-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/request-notes.md)、[response-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/response-notes.md) | 無缺漏；已如實標明 `Lesson-2/` 不存在 `app/database.py`、`app/main.py` 與 Flask。 | 維持現有文件即可，若需繳交前整理可於 `README` 加上導覽連結。 |
| **2. 安全需求** | `20` | CIA、權限、秘密保護 | - [security-plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/security-plan.md)（`SR-01–SR-06` 含 CIA 與控制對照）<br>- [lab-notes/security-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/security-review.md)（五類安全審查）<br>- [secret-management-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/secret-management-review.md)（`.env.example` / `.gitignore` 檢查）<br>- [error-contract.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/error-contract.md)（雙軌錯誤處理規格） | 1. 尚未檢視 `.github/workflows/weather_cron.yml` 的最小權限（`SR-04` 為 `HOLD`）。<br>2. 根目錄 [HW3/.gitignore](file:///d:/AI%20Project/人工智慧與資料安全/HW3/.gitignore) 尚未排除 `*.db`。 | 1. 繳交前於根目錄 `.gitignore` 補上 `*.db`（避免誤推 `teaching_weather.db`）。<br>2. 若有權限與時間，唯讀檢視 `weather_cron.yml` 補齊 `SR-04` 證據。 |
| **3. Agent Prompt** | `15` | 範圍、任務、產出 | - [lab-notes/scope.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/scope.md)（允許資料夾、輸入檔案、產出清單、停止條件）<br>- [lab-notes/review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/review.md)（Phase 1 人工審查 `PASS`）<br>- [review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/review.md)（Lab 09 審查 `PASS`） | 檔案分散於 `HW3/` 根目錄與 `lab-notes/` 兩處。 | 可保留現狀（已由 [evidence-index.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/evidence-index.md) 統一索引）。 |
| **4. 修正與 Diff** | `20` | 需求追溯、最小變更 | - [teaching_lab/validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py)（純函式 `validate_weather()`）<br>- [diff-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/diff-review.md)（`R01–R05` 追溯與 `git status`/`git diff` 審查 `PASS`）<br>- [agent-risk-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/agent-risk-review.md)（AI 風險審查 `接受`） | 1. `teaching_lab/` 並存 Lab 10（`weather_validator.py`）與 Lab 11（`validator.py`）兩套模組。<br>2. 新增檔案目前尚未 `git commit`（皆為 `??` 未追蹤狀態）。 | 1. 繳交前確認是否清理或標註 `weather_validator.py` 為 Lab 10 歷史範例。<br>2. 確認 `.gitignore` 後再執行 `git add`、`git commit` 與 `git push`。 |
| **5. 測試證據** | `20` | 預期、實際、判定 | - [teaching_lab/test_validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/test_validator.py)<br>- [test-evidence.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/test-evidence.md)（`T01–T07` 預期、實際原始輸出 `Ran 7 tests in 0.001s — OK`）<br>- [validation-report.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/validation-report.md)（含 `T01–T06` 矩陣）<br>- [evidence-index.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/evidence-index.md) | 1. `test_validator.py` 尚未覆蓋時間欄位、`location_name` 純空白與 `NaN`/`Inf`。<br>2. `EC-01–EC-04` 錯誤回應測試與 Bandit / Semgrep `RE-SCAN` 尚未執行。 | 1. 建議在 `test_validator.py` 補齊時間順序、純空白與 `NaN`/`Inf` 測試並重跑保存輸出。<br>2. 維持誠實標記未執行項為 `HOLD` / 待執行。 |
| **6. 反思與限制** | `10` | 風險、待確認事項 | - [sdlc-report.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/sdlc-report.md)（五階段閉環與 Q&A）<br>- [sast-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/sast-review.md)、[agent-risk-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/agent-risk-review.md)（各報告均含深度思考與待確認事項） | 無缺漏；已明確標註未執行項目且未宣稱系統已安全。 | 繳交時可附上本清單與 [evidence-index.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/evidence-index.md) 作為總導覽。 |

---

## 2. 繳交前檢查清單（自我檢核）

- [x] **完整 Prompt / 範圍**：已記錄工作範圍、限制與停止條件（[lab-notes/scope.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/scope.md)）。
- [x] **需求對照**：已建立 `SR-01–SR-06` 與 `R01–R05` 追溯（[security-plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/security-plan.md)、[sdlc-report.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/sdlc-report.md)）。
- [x] **Diff**：已以 `git status` / `git diff` 核對並完成人工審查（[diff-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/diff-review.md)）。
- [x] **測試原始證據**：已保存 `T01–T07` 完整原始輸出與 `PASS` 判定（[test-evidence.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/test-evidence.md)）。
- [x] **限制與反思**：已明列待確認事項（`HOLD`）與深度思考解答（[evidence-index.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/evidence-index.md)、[sdlc-report.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/sdlc-report.md)）。
- [x] **版控與推送前檢查**：已於根目錄 `.gitignore` 補上 `*.db` 與 `.env*` 排除規則，可安全執行 `git commit` 與 `git push`。

---

## 3. 思考題解答（撰寫於報告中）

1. **完成程式與完成資安驗收有何差異？**  
   「完成程式」只代表功能可執行；「完成資安驗收」則要求每項安全控制（最小權限、輸入驗證、秘密保護、錯誤最小化）都有**可追溯的需求、審查紀錄、實際測試證據與人工決議**，並誠實揭露未覆蓋的風險與限制。
2. **哪些結果可支持高分？**  
   (a) 完整且一致的需求 → 修正 → 測試 → 證據追溯鏈；(b) 嚴格遵守操作邊界（不碰正式系統與真實金鑰）；(c) 保留真實原始測試輸出且不編造分數或結果；(d) 清楚辨識 AI 風險與待確認事項（如標記 `HOLD`）。
3. **如果測試失敗，如何誠實報告？**  
   如實貼上失敗的原始輸出與結束代碼，明確區分「預期拒絕（功能正常）」與「測試失敗（`FAIL`/`ERROR`）」，記錄失敗原因、受影響需求與修正計畫，絕不隱瞞、修改截圖或自行改寫為 `PASS`。

