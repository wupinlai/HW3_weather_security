# HTTP 教學回應解析與資料流對照筆記

> [!NOTE]
> 本文件解析的 HTTP 回應與狀態碼比較為**概念教學示例**，未發送任何網路請求。文中亦明確區分「教學示例」與目前 [Lesson-2](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2) 專案之「已確認事實」。

---

## 1. 固定教學 HTTP 回應原文與四段結構標註

```http
HTTP/1.1 200 OK                 <-- [1] Status Line（狀態列：版本、狀態碼、原因短語）
Content-Type: application/json  <-- [2] Headers（回應標頭：描述內容格式等中繼資訊）
                                <-- [3] 空行（CRLF，分隔標頭與本文）
{                               <-- [4] Body（回應本文：實際傳輸的 JSON 天氣資料）
  "location_name": "臺中市",
  "min_temp": 22,
  "max_temp": 28,
  "rain_probability": 20
}
```

| 結構段落 | 內容 | 說明 |
| :--- | :--- | :--- |
| **1. Status Line（狀態列）** | `HTTP/1.1 200 OK` | 由協定版本（`HTTP/1.1`）、狀態碼（`200`）與原因短語（`OK`）組成，代表伺服器成功處理請求。 |
| **2. Headers（標頭）** | `Content-Type: application/json` | 告知瀏覽器／客戶端回應本文的 MIME 媒體類型為 JSON，前端（例如 `fetch().then(r => r.json())`）可據此正確解析資料。 |
| **3. 空行** | *(空白行)* | HTTP 協定的標準分隔符，標示標頭結束、本文（Body）開始。 |
| **4. Body（本文）** | JSON 物件 | 承載實際的天氣預報資料內容。 |

---

## 2. 四種 HTTP 狀態碼用途比較（概念示例，非已確認專案行為）

| 狀態碼 | 名稱 | 用途與觸發情境（概念示例） | 資安／實務注意事項 |
| :--- | :--- | :--- | :--- |
| **`200`** | `OK`（成功） | 請求格式正確且成功查得目標城市天氣資料，於 Body 回傳 JSON 結果。 | 應只回傳必要欄位，避免夾帶資料庫內部結構或敏感欄位。 |
| **`400`** | `Bad Request`（輸入錯誤） | 客戶端傳入不合法的查詢參數（例如缺少必要參數或格式錯誤）。 | 應回傳簡潔的錯誤訊息，避免洩漏後端驗證細節。 |
| **`404`** | `Not Found`（找不到資源） | 請求的路由不存在，或查詢的縣市名稱不在資料庫／允許清單中。 | 統一回應格式，避免暴露檔案系統路徑。 |
| **`500`** | `Internal Server Error`（伺服器錯誤） | 伺服器內部未預期例外（例如 SQLite 連線失敗或程式錯誤）。 | 不可將 Stack Trace 或 SQL 錯誤訊息直接回傳給前端，以免洩漏系統資訊。 |

---

## 3. JSON 欄位解釋與專案事實對照

| 教學示例 JSON 欄位 | 示例值 | 欄位意義 | 與現有專案（[fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py)）已確認事實之對照 |
| :--- | :--- | :--- | :--- |
| `location_name` | `"臺中市"` | 預報目標縣市名稱（字串） | **已確認事實**：SQLite `TemperatureForecasts` 表欄位為 `region_name`；匯出至 `public/data/weather.json` 後欄位名為 `county`。 |
| `min_temp` | `22` | 最低氣溫，單位 °C（數值） | **已確認事實**：SQLite 與 `weather.json` 欄位名皆為 `min_t`（型態 `REAL`）。 |
| `max_temp` | `28` | 最高氣溫，單位 °C（數值） | **已確認事實**：SQLite 與 `weather.json` 欄位名皆為 `max_t`（型態 `REAL`）。 |
| `rain_probability` | `20` | 降雨機率百分比 `0–100`（整數） | **已確認事實**：SQLite 與 `weather.json` 欄位名皆為 `pop`（型態 `INTEGER`）。 |

*(備註：目前 [Lesson-2](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2) 專案採用靜態 JSON 架構，由 [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py) 寫入 `data/weather.db` 並產出 `public/data/weather.json` 供 [public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js) 讀取，實際上並沒有 Flask 動態 API 端點。)*

---

## 4. SQLite → Flask → 瀏覽器 概念資料流（教學示例）

```mermaid
sequenceDiagram
    autonumber
    participant DB as SQLite 資料庫<br/>(TemperatureForecasts)
    participant F as Flask 應用<br/>(@app.route("/api/weather"))
    participant B as 瀏覽器前端<br/>(fetch + JSON 解析)

    B->>F: GET /api/weather?city=Taichung HTTP/1.1
    F->>F: 驗證查詢參數 city（白名單 / 轉為對應縣市名稱）
    F->>DB: 參數化查詢 SELECT region_name, min_t, max_t, pop ...
    DB-->>F: 回傳查詢結果列
    F->>F: 序列化工整為教學示例 JSON 結構<br/>設定 Status 200 OK 與 Content-Type: application/json
    F-->>B: HTTP/1.1 200 OK + Headers + 空行 + JSON Body
    B->>B: 依 Content-Type 解析 JSON，更新地圖標記與天氣資訊卡
```

