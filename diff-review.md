# 安全程式碼 Diff 審查與需求追溯報告（Lab 11-2）

> [!NOTE]
> 本報告依 `git status -s` 與 `git diff --stat` 實測結果整理，針對教學驗證模組（[validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py)、[test_validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/test_validator.py)）進行需求追溯與 Diff 審查。**本報告不自動批准，亦不進行任何額外修改，產出後等待人工審查。**

---

## 1. Git Diff 摘要（新增、刪除、修改）

依據 `git status -s` 與 `git diff --stat` 之實際輸出：
- **新增檔案（Untracked `??`）**：
  - [teaching_lab/validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py)（新增純資料驗證模組 `validate_weather()`）
  - [teaching_lab/test_validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/test_validator.py)（新增 `T01–T06` 與型態測試）
  - [validation-report.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/validation-report.md)（新增／更新驗證證據報告）
  - *(其餘同工作區先前的教學筆記與檔案亦為 `??` 未追蹤狀態：`lab-notes/`、`request-notes.md`、`response-notes.md`、`review.md`、`security-plan.md`、`synthetic_weather_doc.md`、`synthetic_weather_sample.json`、`url-notes.md`)*
- **刪除檔案**：**無**（0 個檔案刪除）。
- **既有已追蹤檔案變更**：**無**（`git diff --stat` 無輸出；`Lesson-2/` 正式專案與既有資料庫未受更動）。

---

## 2. 需求追溯矩陣（`R01–R05`）

| ID | 控制要求 | 修改位置（檔案與行號） | 對應測試 / 證據 | 追溯狀態 |
| :--- | :--- | :--- | :--- | :--- |
| **R01** | 必填檢查 | [validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py#L53-L58) | `T06`（`test_T06_missing_location_name`） | 已覆蓋 |
| **R02** | 數值型態 | [validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py#L23-L27)、[L66-L80](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py#L66-L80) | 型態測試（`test_type_check_numeric_fields`） | 已覆蓋 |
| **R03** | PoP 範圍（`0–100`） | [validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py#L79-L83) | `T02–T04`（`test_T02`、`test_T03`、`test_T04`） | 已覆蓋 |
| **R04** | 溫度一致性（`min <= max`） | [validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py#L74-L75) | `T05`（`test_T05_temp_inconsistent`） | 已覆蓋 |
| **R05** | 錯誤最小化（固定代碼與簡短訊息） | [validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py#L39-L40) | [validation-report.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/validation-report.md)（實測 `errors` 輸出） | 已覆蓋 |

---

## 3. Diff 審查清單

| 審查面向 | 判斷標準 | 審查觀察 |
| :--- | :--- | :--- |
| **範圍** | 僅教學目錄 | **符合**：所有程式碼變更僅限於 `teaching_lab/`，未觸及 `Lesson-2/`。 |
| **行為** | 符合資料契約 | **符合**：檢查必填、數值型態（排除 `bool`、`NaN`、`Inf`）、`0 <= PoP <= 100`、`min_temp <= max_temp` 及時間順序。 |
| **秘密** | 不出現在程式或紀錄 | **符合**：無任何 API Key、`.env` 讀取或敏感字串。 |
| **副作用** | 不寫入原始資料庫 | **符合**：`validate_weather()` 為純記憶體運算函式，無檔案、資料庫或網路 I/O。 |
| **證據** | 每項需求對應測試 | **符合**：`R01–R05` 皆可追溯至 `test_validator.py`（`Ran 7 tests in 0.001s — OK`）與 `validation-report.md`。 |
| **維護** | 命名清楚且責任單一 | **部分注意**：`validator.py` 本身職責單一，但 `teaching_lab/` 內同時留有 Lab 10 的 `weather_validator.py` 與 Lab 11 的 `validator.py`，後續可評估是否保留註記或整併。 |

---

## 4. 行為差異、未覆蓋需求與可能副作用

1. **行為差異（相較於 Lab 10）**：
   - Lab 10 的 `weather_validator.py` 回傳 `(bool, list[str])`；Lab 11 的 `validator.py` 回傳結構化字典 `{"valid": bool, "errors": [{"code", "field", "message"}]}`，並固定錯誤代碼（`MISSING_FIELD`、`INVALID_TYPE`、`OUT_OF_RANGE`、`INCONSISTENT_RANGE`、`INVALID_VALUE`、`INVALID_FORMAT`、`INVALID_STRUCTURE`）。
2. **未覆蓋需求／測試缺口（在 `test_validator.py` 中）**：
   - `location_name` 純空白（`INVALID_VALUE`）與 `forecast_start` / `forecast_end` 格式及時間順序（`INVALID_FORMAT`、`INCONSISTENT_RANGE`）在 `validator.py` 已實作，但**未包含於 `test_validator.py` 的 7 項測試中**。
   - 非 `dict` 根結構（`INVALID_STRUCTURE`）與 `float('nan')` / `float('inf')` 邊界案例尚未在 `test_validator.py` 直接測試。
3. **可能副作用**：
   - `validator.py` 為純函式，不修改輸入 `record`、不讀寫資料庫、不發送網路請求，對既有系統無執行期副作用。

---

## 5. 深度思考

1. **程式改得越多越安全嗎？**  
   **否。** 改動範圍越大，引入新 Bug、破壞既有行為或擴大攻擊面的風險越高；安全修正應遵循**最小修改原則（Minimal Change）**，精準修補目標問題。
2. **為何測試通過仍需審查？**  
   因為測試只驗證「已寫出的測試案例」是否通過，無法自動發現**測試未覆蓋的盲點**、不當的錯誤訊息洩漏、過大的修改範圍或需求與實作之間的語意偏差。
3. **需求、程式與測試不一致時該如何處理？**  
   應**暫停核准（`HOLD` 或 `REVISE`）**，先釐清哪一方為準（以已審查的安全需求／資料契約為基準），修正程式或補齊測試，並重新執行驗證直到三者完全一致且證據齊全。

---

## 6. 人工審查決議（已記錄）

- **目前狀態**：**已通過審查（PASS）**
- **審查決議**：`[x] PASS（證據完整）` / `[ ] REVISE（要求修正）` / `[ ] HOLD（資訊不足）`
- **決議理由**：人工審查確認證據完整，通過（`pass`）。
- **審查人 / 日期**：`人工審查 / 2026-12-07`

