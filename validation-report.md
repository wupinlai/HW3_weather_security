# 資料驗證測試矩陣與安全證據報告（Lab 10-2）

> [!NOTE]
> 本報告對應獨立教學目錄 [teaching_lab](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab) 內的純函式離線單元測試，**只操作教學合成資料，未修改任何正式 API 或既有資料庫，亦未發送網路請求**。

---

## 1. 可重現測試檔案與執行指令
- **純資料驗證函式**：[weather_validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/weather_validator.py)（`validate_weather_record`）
- **T01–T06 固定測試矩陣**：[test_matrix_t01_t06.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/test_matrix_t01_t06.py)
- **可重現執行指令**：
  ```bash
  python -m unittest discover -s teaching_lab -p "test_matrix_t01_t06.py" -v
  ```

---

## 2. T01–T06 測試矩陣（預期 vs 實際結果與失敗原因）

| 案例 | 合成輸入摘要 | 安全意義 | 預期結果 | 實際執行結果 | 實際回傳失敗原因（`errors`） |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **T01** | `min_temp=22, max_temp=28, rain_probability=20` | 完整性 | 接受（`ok=True`） | **PASS**（`ok=True`） | `[]`（無錯誤） |
| **T02** | `rain_probability=0` | 下界 | 接受（`ok=True`） | **PASS**（`ok=True`） | `[]`（無錯誤） |
| **T03** | `rain_probability=100` | 上界 | 接受（`ok=True`） | **PASS**（`ok=True`） | `[]`（無錯誤） |
| **T04** | `rain_probability=101` | 數值範圍 | 拒絕（`ok=False`） | **PASS**（`ok=False`） | `['rain_probability 超出範圍 (0–100): 101']` |
| **T05** | `min_temp=28, max_temp=22` | 跨欄位一致性 | 拒絕（`ok=False`） | **PASS**（`ok=False`） | `['溫度順序錯誤: max_temp (22) 不可小於 min_temp (28)。']` |
| **T06** | 缺少 `location_name` | 必要欄位 | 拒絕（`ok=False`） | **PASS**（`ok=False`） | `['缺少必要欄位: location_name']` |

- **本機實測彙總**：`Ran 6 tests in 0.002s` — **`OK`**（exit code `0`）。

---

## 3. 深度思考

1. **邊界值為何重要？**  
   大多數邏輯錯誤與安全漏洞常發生在邊界條件（例如 `<` 誤寫為 `<=` 導致 `0` 或 `100` 被誤拒，或 `101` 被誤放行）。透過明確測試下界（`T02: 0`）、上界（`T03: 100`）與緊鄰越界值（`T04: 101`），可驗證範圍判斷是否精確。
2. **型態正確等於內容可信嗎？**  
   **否。** 例如 `T04`（`101` 是合法 `int`）與 `T05`（`28` 與 `22` 都是合法 `int`）在型態上完全正確，但在業務語意與資料完整性上卻是不合法的；此外，來源是否可信、字串是否含惡意負載，也無法僅靠型態檢查保證。
3. **測試通過能證明什麼？**  
   測試通過只證明**在已定義的資料契約與測試案例集合（`T01–T06`）下**，驗證函式的行為符合預期；它**不能**證明系統已無其他未覆蓋的輸入異常、執行環境風險或網路層漏洞。

---

## 4. Lab 11｜最小安全修正：`validate_weather()` 純函式與變更地圖

> [!NOTE]
> 依已審查之資料契約，僅於獨立教學目錄 [teaching_lab](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab) 實作最小安全修正模組，**未變更正式應用（`Lesson-2/`）、既有資料庫或外部服務**。

### 4.1 檔案差異（變更地圖）

| 檔案 / 項目 | 變更類型 | 說明（變更內容與目的） |
| :--- | :--- | :--- |
| [teaching_lab/validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/validator.py) | **新增** | 實作 `validate_weather()` 純函式（單一職責），檢查必填、型態、範圍（`0 <= PoP <= 100`）與跨欄位一致性（`min_temp <= max_temp`、`forecast_start < forecast_end`），回傳固定格式 `{"valid": bool, "errors": [{"code", "field", "message"}]}`。 |
| [teaching_lab/test_validator.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/test_validator.py) | **新增** | 使用 `T01–T06` 固定樣本與額外型態檢查測試 `validate_weather()`。 |
| [validation-report.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/validation-report.md) | **更新** | 補充 Lab 11 檔案差異、實際測試輸出與深度思考結論。 |
| `Lesson-2/`（正式應用與資料庫） | **無變更** | 嚴格維持零修改、零外部連線。 |

### 4.2 `validate_weather()` 預期與實際測試結果

執行指令：`python -m unittest discover -s teaching_lab -p "test_validator.py" -v`

| 測試項目 | 預期結果 | 實際執行輸出 |
| :--- | :--- | :--- |
| **T01**（正常範例） | `valid=True`, `errors=[]` | **ok**：`{'valid': True, 'errors': []}` |
| **T02**（下界 `PoP=0`） | `valid=True`, `errors=[]` | **ok**：`{'valid': True, 'errors': []}` |
| **T03**（上界 `PoP=100`） | `valid=True`, `errors=[]` | **ok**：`{'valid': True, 'errors': []}` |
| **T04**（越界 `PoP=101`） | `valid=False`, `code="OUT_OF_RANGE"` | **ok**：`{'valid': False, 'errors': [{'code': 'OUT_OF_RANGE', 'field': 'rain_probability', 'message': 'rain_probability 須介於 0 至 100'}]}` |
| **T05**（`min=28, max=22`） | `valid=False`, `code="INCONSISTENT_RANGE"` | **ok**：`{'valid': False, 'errors': [{'code': 'INCONSISTENT_RANGE', 'field': 'min_temp,max_temp', 'message': 'min_temp 不可大於 max_temp'}]}` |
| **T06**（缺 `location_name`） | `valid=False`, `code="MISSING_FIELD"` | **ok**：`{'valid': False, 'errors': [{'code': 'MISSING_FIELD', 'field': 'location_name', 'message': '缺少必要欄位: location_name'}]}` |
| **TYPE**（`"22°C"`, `True`） | `valid=False`, `code="INVALID_TYPE"` | **ok**：`{'valid': False, 'errors': [{'code': 'INVALID_TYPE', 'field': 'min_temp', 'message': 'min_temp 須為數值'}, {'code': 'INVALID_TYPE', 'field': 'rain_probability', 'message': 'rain_probability 須為數值'}]}` |

- **本機實測彙總**：`Ran 7 tests in 0.001s` — **`OK`**（exit code `0`）。

### 4.3 Lab 11 深度思考

1. **驗證應放在哪一層？**  
   核心安全驗證必須放在**可信的伺服器端／資料寫入邊界**（例如寫入資料庫或產出快取前），不可僅依賴前端驗證（前端可被繞過）；前端驗證僅作為提升使用者體驗的輔助。
2. **錯誤訊息如何兼顧除錯與保密？**  
   採用**固定錯誤代碼（如 `OUT_OF_RANGE`、`MISSING_FIELD`）＋ 簡短欄位提示**（如 `rain_probability 須介於 0 至 100`），讓呼叫端能明確定位錯誤原因，同時不輸出原始輸入秘密、堆疊追蹤（Stack Trace）、檔案路徑或 SQL 細節。
3. **六個測試足以證明安全嗎？**  
   **不足以。** `T01–T06` 僅能驗證這六組已定義的邊界與契約規則是否有效，無法涵蓋所有異常輸入（如極端字串、Unicode、XSS 負載、併發寫入或部署標頭問題），仍須搭配完整 SDLC 審查與持續測試。


