# 資安實驗紀錄與證據追溯索引（Lab 18：`evidence-index.md`）

> [!NOTE]
> 本索引彙整 `HW3` 工作區內所有教學實驗 Markdown 文件與測試證據。**已遮蔽任何敏感資訊，未讀取 `.env` 或真實金鑰；缺失或尚未執行之證據一律標示為「待確認（HOLD）」。**
> - **本機版本識別**：`main@f1e9467`（含本機教學實驗工作區產出，[Lesson-2](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2) 原始專案零修改）

---

## 1. 實驗文件與證據來源清單

| 類別 | 檔案名稱 | 用途與證據摘要 |
| :--- | :--- | :--- |
| **範圍與架構** | [lab-notes/scope.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/scope.md)、[lab-notes/architecture.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/architecture.md)、[lab-notes/fixture.json](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/fixture.json) | 唯讀盤點 `Lesson-2` 架構、資料流與教學測試樣本。 |
| **HTTP 學習筆記** | [url-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/url-notes.md)、[request-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/request-notes.md)、[response-notes.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/response-notes.md) | URL、HTTP Request、HTTP Response 與概念資料流解析。 |
| **安全計畫與審查** | [security-plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/security-plan.md)、[review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/review.md)、[lab-notes/review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/review.md)、[lab-notes/security-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/security-review.md) | 六項安全需求（`SR-01–SR-06`）、五類安全審查與人工 `PASS` 決議。 |
| **驗證模組與測試證據** | [validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py)、[test_validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/test_validator.py)、[validation-report.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/validation-report.md)、[test-evidence.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/test-evidence.md) | `validate_weather()` 純函式實作與 `T01–T07` 離線單元測試原始輸出。 |
| **Diff、錯誤、秘密、SAST、Agent 風險與 SDLC 總結** | [diff-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/diff-review.md)、[error-contract.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/error-contract.md)、[secret-management-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/secret-management-review.md)、[sast-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/sast-review.md)、[agent-risk-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/agent-risk-review.md)、[sdlc-report.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/sdlc-report.md) | `R01–R05` Diff 追溯、雙軌錯誤規格、金鑰隔離審查、SAST 防禦表、AI 風險審查與五階段 SDLC 閉環報告。 |

---

## 2. 測試與安全證據索引表（含需求編號、版本、預期、實際與判定）

### A. 教學驗證單元測試（`T01–T07`）

| 案例編號 | 需求編號 | 版本 | 證據來源 | 預期 | 實際 | 判定 | 理由（人工判斷） |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **T01** | `SR-02` | `main@f1e9467` + `teaching_lab` | [test-evidence.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/test-evidence.md)、[test_validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/test_validator.py) | 接受 | `{'valid': True, 'errors': []}` | **PASS** | 正常資料通過驗證，與預期一致。 |
| **T02** | `R03` / `SR-02` | `main@f1e9467` + `teaching_lab` | [test-evidence.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/test-evidence.md) | 接受 | `{'valid': True, 'errors': []}` | **PASS** | 降雨機率下界 `PoP=0` 正確接受。 |
| **T03** | `R03` / `SR-02` | `main@f1e9467` + `teaching_lab` | [test-evidence.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/test-evidence.md) | 接受 | `{'valid': True, 'errors': []}` | **PASS** | 降雨機率上界 `PoP=100` 正確接受。 |
| **T04** | `R03` / `SR-02` | `main@f1e9467` + `teaching_lab` | [test-evidence.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/test-evidence.md) | 拒絕 | `valid=False`, `code='OUT_OF_RANGE'` | **PASS** | 越界值 `PoP=101` 被成功拒絕並回傳固定錯誤碼。 |
| **T05** | `R04` / `SR-02` | `main@f1e9467` + `teaching_lab` | [test-evidence.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/test-evidence.md) | 拒絕 | `valid=False`, `code='INCONSISTENT_RANGE'` | **PASS** | `min=28 > max=22` 跨欄位不一致被正確拒絕。 |
| **T06** | `R01` / `SR-02` | `main@f1e9467` + `teaching_lab` | [test-evidence.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/test-evidence.md) | 拒絕 | `valid=False`, `code='MISSING_FIELD'` | **PASS** | 缺少 `location_name` 被正確拒絕。 |
| **T07** | `R02` / `SR-02` | `main@f1e9467` + `teaching_lab` | [test_validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/test_validator.py) | 拒絕 | `valid=False`, `code='INVALID_TYPE'` | **PASS** | 文字 `"22°C"` 與 `bool` (`True`) 被正確拒絕。 |
| **T08** | `R01` / `SR-02` | `main@f1e9467` + `teaching_lab` | [test_validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/test_validator.py) | 拒絕 | `valid=False`, `code='INVALID_VALUE'` | **PASS** | 純空白 `location_name` 被正確拒絕。 |
| **T09** | `SR-02` | `main@f1e9467` + `teaching_lab` | [test_validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/test_validator.py) | 拒絕 | `INCONSISTENT_RANGE` / `INVALID_FORMAT` | **PASS** | 時間倒置與無效日期格式皆被正確拒絕。 |
| **T10** | `R02` / `SR-02` | `main@f1e9467` + `teaching_lab` | [test_validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/test_validator.py) | 拒絕 | `INVALID_TYPE` / `INVALID_STRUCTURE` | **PASS** | `NaN`/`Inf` 與非 `dict` 根結構皆被正確拒絕。 |

### B. 治理、靜態分析與待確認證據（缺失證據標為待確認）

| 項目編號 | 需求編號 | 版本 | 證據來源 | 預期 | 實際 | 判定 | 理由（人工判斷） |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **EV-01** | `R01–R05` | `main@f1e9467` + `HW3` | [diff-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/diff-review.md) | 僅教學目錄變更、`Lesson-2` 零異動 | `git status` 確認僅新增教學檔，`Lesson-2` 零變更 | **PASS** | 已由人工審查確認（`2026-12-07`）。 |
| **EV-02** | `SR-05` | `main@f1e9467` + `HW3` | [secret-management-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/secret-management-review.md)、[HW3/.gitignore](file:///d:/AI%20Project/人工智慧與資料安全/HW3/.gitignore) | 無硬編碼金鑰、不讀取 `.env`、排除 `*.db` | 已補齊根目錄 `*.db` 與 `.env*` 排除規則 | **PASS** | 唯讀檢查通過且版控隔離已補齊。 |
| **EV-03** | `SR-01` / `SR-03` | `main@f1e9467` + `teaching_lab` | [error_handler.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/error_handler.py)、[test_error_handler.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/test_error_handler.py) | `EC-01–EC-04` 雙軌錯誤回應與金鑰遮罩 | `5/5` 單元測試通過（`Authorization=***` 遮罩驗證成功） | **PASS** | 公開最小揭露與內部日誌遮罩皆已實測驗證。 |
| **EV-04** | `SR-04` | `main@f1e9467` | [weather_cron.yml](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/.github/workflows/weather_cron.yml#L9-L36) | 確認 `.github/workflows/weather_cron.yml` 最小權限 | 已唯讀檢視：`permissions: contents: write`，金鑰來自 `secrets.CWA_API_KEY` | **PASS** | 僅授予更新 `weather.json` 所需之最小權限。 |
| **EV-05** | `SAST` | `main@f1e9467` | [sast-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/sast-review.md) | 讀取 Bandit / Semgrep 報告並核對證據 | **待確認**（工作區尚無 SAST 掃描報告檔） | **HOLD** | 缺原始工具掃描輸出，不可假定已通過。 |
| **EV-06** | `SDLC` | `main@f1e9467` + `HW3` | [sdlc-report.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/sdlc-report.md) | 整合五階段閉環追溯，未執行項標記待執行 | 已完成五階段整合並明確標記 `RE-SCAN` / `SR-04` / `EC-01–EC-04` 待執行 | **PASS** | 完整追溯且不誇大安全性，符合人工判斷標準。 |

---

## 3. 問題討論（思考與延伸）

1. **如何重現另一組的結果？**  
   必須同時取得該組的**程式版本識別（Git Commit Hash）**、**固定測試樣本（如 `T01–T07`）**、**環境相依套件規格**與**可重現執行指令**（如 `python -m unittest discover -s teaching_lab -p "test_validator.py" -v`），在本機離線重跑並比對實際輸出與判定結果。
2. **缺乏原始證據可否宣稱 `PASS`？**  
   **不可以。** 沒有實際檔案引用、Diff 或測試輸出作為原始證據時，一律只能標示為 **待確認（HOLD）**，不可憑推測或口頭說明宣稱通過。
3. **紀錄中應避免哪些資料？**  
   應嚴格避免記錄真實 API 金鑰（`CWA_API_KEY`）、`.env` 內容、Token、含 `Authorization` 的完整請求 URL、使用者隱私資料，以及會暴露系統內部路徑或 SQL 結構的未遮罩堆疊追蹤。

