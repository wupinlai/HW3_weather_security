# AI-assisted Secure SDLC 完整閉環總結報告（Lab 17：`sdlc-report.md`）

> [!IMPORTANT]
> 本報告整合 `HW3` 教學實驗的五階段紀錄（**SCAN → PROPOSE → FIX → RE-SCAN → VERIFY**），建立需求、修正、測試與證據的完整追溯關係。**未執行項目明確標記為「待執行」，絕不宣稱整個系統「已安全」。**

---

## 1. 五階段閉環執行總覽

```text
[1. SCAN] ──▶ [2. PROPOSE] ──▶ [3. FIX] ──▶ [4. RE-SCAN (待執行)] ──▶ [5. VERIFY]
```

| 階段 | 輸入 | 工作內容 | 對應證據文件 | 停止條件 | 目前狀態 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. SCAN**<br>*(掃描／蒐集現況)* | `Lesson-2` 設計與原始碼（唯讀）、HTTP 學習筆記 | 盤點架構、五類安全審查、秘密管理檢查與 SAST 防禦性判讀 | - [scope.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/scope.md)<br>- [architecture.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/architecture.md)<br>- [security-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/security-review.md)<br>- [secret-management-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/secret-management-review.md)<br>- [sast-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/sast-review.md) | 證據不足 | **部分完成（SAST 工具掃描待執行）** |
| **2. PROPOSE**<br>*(提出安全方案)* | TryHackMe HTTP 知識、`SCAN` 審查發現 | 制定六項可驗收安全需求（`SR-01–SR-06`）、雙軌錯誤規格並進行計畫審查 | - [security-plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/security-plan.md)<br>- [error-contract.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/error-contract.md)<br>- [review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/review.md)（決議：`PASS`） | 規格未核准 | **已完成（已核准 PASS）** |
| **3. FIX**<br>*(實作修正)* | 已核准之資料契約與安全計畫 | 僅於獨立教學目錄實作 `validate_weather()` 純函式、檢視 Git Diff 與 AI Agent 風險 | - [validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py)<br>- [diff-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/diff-review.md)（決議：`PASS`）<br>- [agent-risk-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/agent-risk-review.md)（決議：`接受`） | 超出範圍 | **已完成（正式系統零變更）** |
| **4. RE-SCAN**<br>*(重新掃描與比較)* | 修正後模組（`validator.py`）與修正前報告 | 重新執行 Bandit / Semgrep 掃描並比對前後告警變化 | - [sast-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/sast-review.md) | 結果不明 | **待執行（尚未執行 Bandit/Semgrep）** |
| **5. VERIFY**<br>*(驗證與收斂)* | 固定測試矩陣 `T01–T07` | 執行離線單元測試、核對預期與實際輸出並建立證據索引 | - [test_validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/test_validator.py)<br>- [validation-report.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/validation-report.md)<br>- [test-evidence.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/test-evidence.md)<br>- [evidence-index.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/evidence-index.md) | 測試失敗 | **已完成教學驗證（`7/7` PASS）** |

---

## 2. 需求 → 修正 → 測試 → 證據 追溯矩陣

| 需求編號 | 控制要求 | 修正／實作位置 | 對應測試案例 | 證據文件 | 目前狀態 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **R01 / SR-02** | 必填欄位檢查（缺欄位即拒絕） | [validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py#L53-L58) | `T06`（`test_T06_missing_location_name`） | [test-evidence.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/test-evidence.md) | **已驗證 PASS** |
| **R02 / SR-02** | 數值型態檢查（排除文字與 `bool`） | [validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py#L23-L27)、[L66-L80](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py#L66-L80) | `T07`（`test_type_check_numeric_fields`） | [test-evidence.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/test-evidence.md) | **已驗證 PASS** |
| **R03 / SR-02** | 降雨機率範圍（`0 <= PoP <= 100`） | [validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py#L79-L83) | `T02`、`T03`、`T04` | [test-evidence.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/test-evidence.md) | **已驗證 PASS** |
| **R04 / SR-02** | 跨欄位溫度一致性（`min <= max`） | [validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py#L74-L75) | `T05`（`test_T05_temp_inconsistent`） | [test-evidence.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/test-evidence.md) | **已驗證 PASS** |
| **R05 / SR-01, SR-03** | 錯誤最小化與雙軌回應規格 | [validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py#L39-L40)、[error-contract.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/error-contract.md) | `T04–T07` 錯誤碼輸出（`EC-01–EC-04` 測試待補） | [validation-report.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/validation-report.md) | **部分完成（`EC-01–EC-04` 測試待執行）** |
| **SR-04** | 最小權限（排程 `GITHUB_TOKEN` 檢查） | 尚未修改 | 無 | [review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/review.md)（`HOLD`） | **待執行（未讀取 `weather_cron.yml`）** |
| **SR-05** | 秘密保護（`.env` 隔離與 `*.db` 排除） | [Lesson-2/.gitignore](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/.gitignore) | 唯讀盤點（根目錄 `HW3/.gitignore` 補 `*.db` 待確認） | [secret-management-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/secret-management-review.md) | **部分完成（根目錄規則待確認）** |
| **SAST RE-SCAN** | 修正後靜態安全掃描比對 | [validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py) | 尚未執行 Bandit / Semgrep | [sast-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/sast-review.md) | **待執行** |

---

## 3. 思考與討論（Q&A）

1. **`RE-SCAN` 和 `VERIFY` 為何不同？**  
   - **`RE-SCAN`** 是用靜態分析工具（如 Bandit / Semgrep）重新檢查「程式碼結構與已知危險模式是否已消除、未引入新告警」。  
   - **`VERIFY`** 則是透過功能與安全單元測試（如 `T01–T07`）驗證「實際執行行為是否符合業務需求與資料契約」。兩者檢查維度不同，缺一不可。
2. **告警減少但功能退化是否通過？**  
   **不通過。** 若為了消除告警而把功能刪掉或破壞原有正常行為（例如把 `T01–T03` 合法天氣資料也一起拒絕），`VERIFY` 階段的單元測試就會失敗，必須退回修正。
3. **哪些情況必須退回 `PROPOSE`？**  
   - 發現原始安全需求或資料契約定義不完整／互相矛盾；  
   - 修正方案超出原訂工作範圍（例如必須改動正式資料庫或外部介面）；  
   - `RE-SCAN` 或 `VERIFY` 發現既有設計控制無法兼顧安全性與功能可用性。

