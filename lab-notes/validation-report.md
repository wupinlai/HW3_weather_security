# 天氣資料完整性：驗證規格與本機測試結果（Lab 10）

> [!NOTE]
> 本實驗為**純本機離線資料驗證**，**未發送任何 HTTP 請求，亦未修改 [Lesson-2](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2) 原始 API 或既有資料庫**。

---

## 1. 產出程式與測試檔案
- **純資料驗證函式**：[weather_validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/weather_validator.py)（`validate_weather_record(record)`）
- **離線單元測試**：[test_weather_validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/test_weather_validator.py)（`TestWeatherValidator`，共 8 項測試）

---

## 2. 驗證規格（`weather_forecasts` 資料契約）

| 欄位名稱 | 必填 | 資料契約（型態與規則） | 正常範例 | 對應 `Lesson-2` `TemperatureForecasts` 欄位 |
| :--- | :--- | :--- | :--- | :--- |
| `location_name` | 是 | 非空文字（`str`，去除空白 `.strip()` 後長度 `> 0`） | `"臺中市"` | `region_name` |
| `min_temp` | 是 | 有限數值（`int` / `float`，排除 `bool`、`NaN`、`Inf`） | `22` | `min_t` |
| `max_temp` | 是 | 有限數值且 `max_temp >= min_temp` | `28` | `max_t` |
| `rain_probability` | 是 | 有限數值且 `0 <= rain_probability <= 100`（含 `0` 與 `100`） | `20` | `pop` |
| `forecast_start` | 是 | 有效日期時間字串（ISO 8601），且早於 `forecast_end` | `"2025-01-17T06:00:00"` | `start_time` |
| `forecast_end` | 是 | 有效日期時間字串（ISO 8601），且晚於 `forecast_start` | `"2025-01-20T06:00:00"` | `end_time` |

---

## 3. 本機測試結果（區分預期與實際）

執行指令：`python -m unittest discover -s teaching_lab -p "test_*.py" -v`

| 測試案例名稱 | 測試情境 | 預期判斷 | 實際執行結果 |
| :--- | :--- | :--- | :--- |
| `test_valid_record_accepted` | 標準正常範例（臺中市、`22`~`28`°C、`20%`） | 接受（`True, []`） | **ok** |
| `test_boundary_values_accepted` | 邊界值（`min == max`、`pop = 0` 與 `100`） | 接受（`True, []`） | **ok** |
| `test_missing_required_fields_rejected` | 缺少 `location_name`、`max_temp` | 拒絕並記錄缺漏欄位 | **ok** |
| `test_whitespace_location_name_rejected` | `location_name` 僅含空白 `"   "` | 拒絕並記錄空字串錯誤 | **ok** |
| `test_temperature_order_error_rejected` | `min_temp = 30`、`max_temp = 25`（`max < min`） | 拒絕並記錄溫度順序錯誤 | **ok** |
| `test_rain_probability_out_of_range_rejected` | `rain_probability = -1` 與 `101` | 拒絕並記錄超出範圍 | **ok** |
| `test_type_mismatch_rejected` | `"22°C"`、`"20%"` 字串及 `bool`（`True`） | 拒絕並記錄型態錯誤 | **ok** |
| `test_time_order_error_rejected` | `forecast_start > forecast_end` | 拒絕並記錄時間順序錯誤 | **ok** |

- **實際彙總輸出**：`Ran 8 tests in 0.001s` — **`OK`**（exit code `0`）。

---

## 4. 深度問題解答

1. **JSON 可解析就代表資料可信嗎？**  
   **否。** `json.loads()` 成功僅代表「語法格式合法」，不代表欄位齊全、型態正確（例如 `"22°C"` 也是合法 JSON 字串）或數值合理（例如 `pop: 150` 或 `max_temp < min_temp`）。
2. **HTTP `200` 可以證明氣溫正確嗎？**  
   **否。** `HTTP 200 OK` 只表示伺服器成功回傳回應，無法保證回傳的氣溫數值未受污染、未倒置或符合業務邏輯。
3. **資料契約如何保護完整性？**  
   透過在「輸入邊界」明確定義必填欄位、型態、數值邊界與欄位間邏輯關係（如 `max_temp >= min_temp`），並在寫入資料庫或送交前端前強制執行驗證，可即時攔截畸形或惡意資料，確保 `Integrity = 來源可信 × 結構正確 × 數值合理`。

