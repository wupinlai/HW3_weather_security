# 合成天氣資料欄位對照與教學說明

> [!NOTE]
> 目前專案（`Lesson-2/`）中不存在 `app/database.py`，實際 SQLite 資料表 `TemperatureForecasts` 定義於 [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L79-L92)。本文件與獨立教學 JSON 檔 [synthetic_weather_sample.json](file:///d:/AI%20Project/人工智慧與資料安全/HW3/synthetic_weather_sample.json) 均未讀取任何真實 API 金鑰，亦未改動任何既有資料庫。

---

## 1. 教學用合成資料檔案
- **檔案路徑**：[synthetic_weather_sample.json](file:///d:/AI%20Project/人工智慧與資料安全/HW3/synthetic_weather_sample.json)
- **包含內容**：
  1. `db_record`：對應 SQLite `TemperatureForecasts` 資料表的完整單筆合成紀錄（共 10 個欄位）。
  2. `frontend_export_sample`：對應 `export_json()` 匯出格式，供對照前端 [public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js) 如何讀取與渲染。

---

## 2. `TemperatureForecasts` 欄位型態、資料來源與預期顯示

| 欄位名稱 | SQLite 型態與約束 | 合成範例值 | 資料來源（設計 / 對應 CWA `F-C0032-001`） | 預期前端顯示（[public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js)） |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `INTEGER PRIMARY KEY AUTOINCREMENT` | `1` | 合成教學序號（寫入 SQLite 時由資料庫自動遞增） | 不直接顯示於前端畫面 |
| `region_name` | `TEXT NOT NULL` | `"臺北市"` | 合成指定縣市；對應 CWA `locationName`（匯出 JSON 時轉為 `county`） | 地圖氣泡顯示 `臺北市`；側邊抽屜標題 `#drawer-county-name` 顯示 `臺北市`，並依 `COUNTY_REGIONS` 標示為 `北部地區` |
| `start_time` | `TEXT NOT NULL` | `"2026-12-07 18:00:00"` | 合成 12 小時預報起點；對應 CWA `weatherElement[].time[].startTime` | 經 `format_slot_name()`（`idx=0`、`hour=18`）轉為時段名稱 `今晚至明晨`，顯示於時段切換按鈕與趨勢卡標籤 |
| `end_time` | `TEXT NOT NULL` | `"2026-12-08 06:00:00"` | 合成 12 小時預報終點；對應 CWA `weatherElement[].time[].endTime` | 與 `start_time` 共同界定該預報時段區間 |
| `min_t` | `REAL` | `18.0` | 合成最低溫（°C）；對應 CWA `MinT` 要素 | 地圖氣泡顯示 `18°~23°`；側邊抽屜 `#drawer-temp-range` 顯示 `18°C ~ 23°C`，並與 `max_t` 平均四捨五入為 `#drawer-avg-temp`：`21` |
| `max_t` | `REAL` | `23.0` | 合成最高溫（°C）；對應 CWA `MaxT` 要素 | 同上顯示於溫度區間；因 `23 < 33`，地圖氣泡**不會**套用 `.hot` 高溫警戒樣式 |
| `pop` | `INTEGER` | `60` | 合成降雨機率（0–100）；對應 CWA `PoP` 要素 | 因 `pop >= 50`，地圖氣泡套用 `.high-rain` 樣式；側邊抽屜 `#drawer-pop` 顯示 `60%`；趨勢卡進度條寬度 `60%`、標籤 `☔ 60%`，且因 `pop >= 60` 套用靛藍至天藍漸層（`#6366f1` → `#38bdf8`） |
| `wx` | `TEXT` | `"陰短暫雨"` | 合成天氣現象描述；對應 CWA `Wx` 要素 | 側邊抽屜 `#drawer-wx` 與趨勢卡顯示 `陰短暫雨`；經 `get_weather_icon()` 含「雨」且非大/豪雨，配對圖示 `🌦️` 顯示於地圖氣泡與 `#drawer-icon` |
| `ci` | `TEXT` | `"稍有寒意至舒適"` | 合成舒適度描述；對應 CWA `CI` 要素 | 側邊抽屜 `#drawer-ci` 顯示 `稍有寒意至舒適` |
| `created_at` | `TIMESTAMP DEFAULT CURRENT_TIMESTAMP` | `"2026-12-07 20:17:00"` | 合成寫入時間戳記（寫入 SQLite 時由資料庫自動填入） | 不直接顯示；前端頂部 `#update-time` 改由 `metadata.update_time` 顯示 `更新時間: 2026-12-07 20:17:00` |

