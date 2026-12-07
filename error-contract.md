# 安全錯誤處理與資訊最小化規格（Lab 13：`error-contract.md`）

> [!NOTE]
> 本文件依已審查之資料契約（[security-plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/security-plan.md)、[validation-report.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/validation-report.md)）設計獨立教學用錯誤回應規格，明確區分「公開回應」與「內部紀錄」。**本文件僅為規格設計與合成案例驗收矩陣，未修改任何正式服務（`Lesson-2/`）。**

---

## 1. 錯誤分類與雙軌分流架構

```text
教學資料 ──▶ 驗證器 / 處理層 ──▶ 錯誤分類
                                  ├──▶ [公開訊息] 簡短訊息 + 事件編號 + 必要處理建議（最小揭露）
                                  └──▶ [內部紀錄] 時間 + 事件類別 + 處理結果 + 需求/欄位（不含秘密）
```

---

## 2. 公開回應 vs 內部紀錄規格

### A. 公開回應規格（回傳給瀏覽器／呼叫端）
- **必要欄位**：
  - `error_code`（固定錯誤代碼，例如 `INVALID_TYPE`、`MISSING_FIELD`、`SERVICE_UNAVAILABLE`、`INTERNAL_ERROR`）
  - `message`（簡短、可理解的公開提示，例如「格式不符」、「資料不完整」、「服務暫時無法使用，請稍後再試」、「處理失敗」）
  - `event_id`（事件追蹤編號，例如 `EVT-20261207-0001`，供使用者回報客服或對應內部紀錄）
  - `action_hint`（必要處理建議，例如「請確認數值欄位型態後重試」）
- **嚴格禁止出現**：Stack Trace、SQL 語句、本機檔案路徑、資料庫表名、`CWA_API_KEY`、含 `Authorization` 的完整 URL 或原始敏感輸入值。

### B. 內部紀錄規格（寫入伺服器／排程日誌）
- **必要欄位**：`timestamp`（時間）、`event_id`（事件編號）、`event_category`（事件類別）、`requirement_id` / `field`（需求編號或欄位名稱）、`outcome`（處理結果，如 `REJECTED` / `FALLBACK` / `FAILED`）。
- **嚴格禁止出現**：API 金鑰、密碼、Token、`Authorization` 參數與個人隱私資料（若例外訊息含 URL，須先執行遮罩 `redact`）。

---

## 3. 四種情境合成案例與預期結果

| 情境 | 合成案例輸入 / 觸發條件 | 預期公開回應（最小揭露） | 預期內部紀錄（可追溯、不含秘密） | 安全目的 |
| :--- | :--- | :--- | :--- | :--- |
| **1. 資料型態錯誤** | `{"min_temp": "22°C", ...}` | `HTTP 400`<br>`{"error_code": "INVALID_TYPE", "message": "格式不符", "event_id": "EVT-001", "action_hint": "請確認數值欄位型態"}` | `time=... | category=VALIDATION_ERROR | req=R02 | field=min_temp | outcome=REJECTED` | **可修正** |
| **2. 缺必要欄位** | 移除 `location_name` | `HTTP 400`<br>`{"error_code": "MISSING_FIELD", "message": "資料不完整", "event_id": "EVT-002", "action_hint": "請補齊必要欄位後重試"}` | `time=... | category=VALIDATION_ERROR | req=R01 | field=location_name | outcome=REJECTED` | **可追溯** |
| **3. 服務暫時失敗** | 模擬外部 API 逾時（Timeout） | `HTTP 503`（或回退提示）<br>`{"error_code": "SERVICE_UNAVAILABLE", "message": "稍後再試", "event_id": "EVT-003", "action_hint": "系統暫時忙碌，請稍後再試"}` | `time=... | category=UPSTREAM_TIMEOUT | event_id=EVT-003 | outcome=FALLBACK_MOCK`（已遮罩 URL 金鑰） | **可用性** |
| **4. 未預期例外** | 模擬未預期內部例外（`RuntimeError`） | `HTTP 500`<br>`{"error_code": "INTERNAL_ERROR", "message": "處理失敗", "event_id": "EVT-004", "action_hint": "請提供事件編號聯繫管理員"}` | `time=... | category=UNHANDLED_EXCEPTION | event_id=EVT-004 | outcome=FAILED`（僅記分類與時間，不外露細節） | **避免內部細節外露** |

---

## 4. 驗收矩陣（Acceptance Matrix）

| 驗收編號 | 對應情境 | 公開回應檢查項目 | 內部紀錄檢查項目 | 預期判定 |
| :--- | :--- | :--- | :--- | :--- |
| **EC-01** | 資料型態錯誤 | 回傳「格式不符」與 `event_id`，無內部堆疊或原始系統路徑 | 記錄時間、需求編號 `R02`、`REJECTED`，不含秘密 | **待驗證 / PASS** |
| **EC-02** | 缺必要欄位 | 回傳「資料不完整」與 `event_id`，不暴露資料庫 Schema 細節 | 記錄時間、需求編號 `R01`、缺漏欄位名稱 `location_name` | **待驗證 / PASS** |
| **EC-03** | 服務暫時失敗 | 回傳「稍後再試」與 `event_id`，不暴露上游 API URL 與金鑰 | 記錄時間、事件編號 `EVT-003`、回退狀態（已遮罩金鑰） | **待驗證 / PASS** |
| **EC-04** | 未預期例外 | 回傳「處理失敗」與 `event_id`，絕無 Stack Trace 或 SQL 訊息 | 記錄時間、事件類別 `UNHANDLED_EXCEPTION` 與處理結果 | **待驗證 / PASS** |

---

## 5. 思考問題解答

1. **除錯方便與保密如何平衡？**  
   透過**「事件編號（`event_id`）關聯雙軌制」**：對外只回傳簡短提示與 `event_id`（保密），對內則以同一 `event_id` 記錄詳細時間、分類與需求／欄位（除錯方便），工程師只需依 `event_id` 即可在受控日誌中定位問題。
2. **哪些訊息對使用者真正必要？**  
   僅三類資訊必要：**發生了什麼事的簡短說明**（例如格式不符、資料不完整、稍後再試）、**可執行的修正或操作建議**，以及**可供回報追蹤的事件編號**。
3. **錯誤紀錄如何避免成為資料外洩來源？**  
   (a) 寫入日誌前遮罩（redact）API Key、Token 與 `Authorization` 參數；(b) 不將整個原始請求 Body 或機密環境變數直接傾印至日誌；(c) 嚴格控管日誌存取權限（避免公開可見），並訂定日誌保留與清理週期。

