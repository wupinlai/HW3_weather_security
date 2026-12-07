# 安全單元測試：證據與判定報告（Lab 12）

> [!NOTE]
> 本報告僅針對獨立教學驗證模組（[validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py) 與 [test_validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/test_validator.py)）執行本機離線單元測試，**未修改正式系統、資料庫，亦未發送任何網路請求**。

---

## 1. T01–T07 測試矩陣與判定總表

| 測試編號 | 需求 | 測試輸入摘要 | 預期行為 | 實際輸出（可核對證據） | 對應測試函式 | 判定 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **T01** | 正常天氣資料 | `臺中市, min=22, max=28, PoP=20` | 接受 | `{'valid': True, 'errors': []}` | `test_T01_valid_normal` | **PASS** |
| **T02** | `PoP=0`（下界） | `rain_probability=0` | 接受 | `{'valid': True, 'errors': []}` | `test_T02_pop_lower_bound` | **PASS** |
| **T03** | `PoP=100`（上界） | `rain_probability=100` | 接受 | `{'valid': True, 'errors': []}` | `test_T03_pop_upper_bound` | **PASS** |
| **T04** | `PoP=101`（越界） | `rain_probability=101` | 拒絕 | `{'valid': False, 'errors': [{'code': 'OUT_OF_RANGE', 'field': 'rain_probability', 'message': 'rain_probability 須介於 0 至 100'}]}` | `test_T04_pop_out_of_range` | **PASS** |
| **T05** | `max < min` | `min_temp=28, max_temp=22` | 拒絕 | `{'valid': False, 'errors': [{'code': 'INCONSISTENT_RANGE', 'field': 'min_temp,max_temp', 'message': 'min_temp 不可大於 max_temp'}]}` | `test_T05_temp_inconsistent` | **PASS** |
| **T06** | 缺必要欄位 | 移除 `location_name` | 拒絕 | `{'valid': False, 'errors': [{'code': 'MISSING_FIELD', 'field': 'location_name', 'message': '缺少必要欄位: location_name'}]}` | `test_T06_missing_location_name` | **PASS** |
| **T07** | 數值欄位是文字／非數值 | `min_temp="22°C", rain_probability=True` | 拒絕 | `{'valid': False, 'errors': [{'code': 'INVALID_TYPE', 'field': 'min_temp', 'message': 'min_temp 須為數值'}, {'code': 'INVALID_TYPE', 'field': 'rain_probability', 'message': 'rain_probability 須為數值'}]}` | `test_type_check_numeric_fields` | **PASS** |

- **本輪需求覆蓋率**：`T01–T07` 共 `7 / 7`（**100%** 已執行並通過）。

---

## 2. 保存之原始測試輸出

- **執行指令**：`python -m unittest discover -s teaching_lab -p "test_validator.py" -v`
- **結束代碼**：`0`

```text
test_T01_valid_normal (test_validator.TestValidator.test_T01_valid_normal) ... ok
test_T02_pop_lower_bound (test_validator.TestValidator.test_T02_pop_lower_bound) ... ok
test_T03_pop_upper_bound (test_validator.TestValidator.test_T03_pop_upper_bound) ... ok
test_T04_pop_out_of_range (test_validator.TestValidator.test_T04_pop_out_of_range) ... ok
test_T05_temp_inconsistent (test_validator.TestValidator.test_T05_temp_inconsistent) ... ok
test_T06_missing_location_name (test_validator.TestValidator.test_T06_missing_location_name) ... ok
test_type_check_numeric_fields (test_validator.TestValidator.test_type_check_numeric_fields) ... ok

----------------------------------------------------------------------
Ran 7 tests in 0.001s

OK
T01 -> {'valid': True, 'errors': []}
T02 -> {'valid': True, 'errors': []}
T03 -> {'valid': True, 'errors': []}
T04 -> {'valid': False, 'errors': [{'code': 'OUT_OF_RANGE', 'field': 'rain_probability', 'message': 'rain_probability 須介於 0 至 100'}]}
T05 -> {'valid': False, 'errors': [{'code': 'INCONSISTENT_RANGE', 'field': 'min_temp,max_temp', 'message': 'min_temp 不可大於 max_temp'}]}
T06 -> {'valid': False, 'errors': [{'code': 'MISSING_FIELD', 'field': 'location_name', 'message': '缺少必要欄位: location_name'}]}
TYPE -> {'valid': False, 'errors': [{'code': 'INVALID_TYPE', 'field': 'min_temp', 'message': 'min_temp 須為數值'}, {'code': 'INVALID_TYPE', 'field': 'rain_probability', 'message': 'rain_probability 須為數值'}]}
```

---

## 3. 未覆蓋項目、異常原因整理與改善建議

1. **測試失敗狀況**：本輪 `T01–T07` 無 `FAIL` 或 `ERROR`；`T04–T07` 回傳 `valid=False` 屬於**預期內的功能拒絕**，代表安全防禦有效。
2. **未覆蓋需求與改善建議**：
   - `validator.py` 雖已實作 `location_name` 純空白檢查、`forecast_start < forecast_end` 時間檢查與 `NaN`/`Inf` 檢查，但在 `test_validator.py` 中尚未納入對應測試案例；建議後續補齊上述測試，並將 `test_type_check_numeric_fields` 命名對齊為 `test_T07_type_check_numeric_fields` 以利直接追溯。

---

## 4. 深度思考

1. **測試通過等於沒有風險嗎？**  
   **否。** 測試通過只代表已寫出的 `T01–T07` 案例符合預期，無法排除未測試到的邊界、部署設定缺漏（如 HTTP 安全標頭）或前端渲染風險（如 `innerHTML` XSS）。
2. **如何區分「功能拒絕」與「測試失敗」？**  
   - **功能拒絕**：被測函式正確拒絕不合法輸入（例如 `T04` 回傳 `valid=False`），符合預期安全規格，因此**測試判定為 PASS**。  
   - **測試失敗（FAIL）**：實際行為與預期規格不符（例如 `PoP=101` 卻被接受，或 `PoP=0` 卻被拒絕）。
3. **覆蓋率高是否代表品質高？**  
   **不一定。** 高覆蓋率只表示程式碼有被執行到，不代表斷言足夠嚴謹、邊界條件齊全或業務／安全邏輯正確；若測試缺乏對錯誤代碼與異常路徑的嚴格斷言，即使覆蓋率 100% 仍可能漏掉漏洞。

