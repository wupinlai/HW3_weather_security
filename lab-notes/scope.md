# 工作範圍與實驗規劃（Scope）

> [!IMPORTANT]
> 本次作業以目前工作區 [HW3](file:///d:/AI%20Project/人工智慧與資料安全/HW3) 及唯讀參考目錄 [Lesson-2](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2)（對應提示詞中之 `AIIS-DIC2-0921` 教材專案）為基準，嚴格遵守**唯讀原始碼、不讀取金鑰、不連線外部 API** 之操作邊界。

---

## 1. 工作範圍（Allowed Scope）
- **唯讀參考目錄**：[Lesson-2](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2)
  - 僅限唯讀檢視文件與程式碼結構；**禁止修改任何原始碼**、**禁止讀取 `.env` 或真實金鑰**、**禁止更動既有資料庫**、**禁止呼叫外部 API**。
- **獨立教學產出目錄**：[lab-notes](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes)
  - 所有教學筆記、架構分析、合成測試資料與審查紀錄皆集中存放於此目錄。

---

## 2. 資料來源（可追溯輸入檔案）
| 指定輸入檔案 | 實際存在狀態 | 可追溯路徑 / 備註 |
| :--- | :--- | :--- |
| `README.md` | 已確認存在 | [Lesson-2/README.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/README.md)（系統架構、目錄結構、技術堆疊與部署說明） |
| `plan.md` | 已確認存在（8 行草稿） | [Lesson-2/plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/plan.md)（僅含專案概述與架構標題） |
| `app/database.py` | **不存在** | 目前專案無 `app/` 目錄；SQLite 建表邏輯實際位於 [Lesson-2/fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L74-L94) |
| `app/main.py` | **不存在** | 目前專案無 Flask `app/main.py`；後端擷取與轉存入口實際位於 [Lesson-2/fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L415-L446)，前端入口位於 [Lesson-2/public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js) |

---

## 3. 產出目錄與檔案清單（`lab-notes/`）
1. [scope.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/scope.md)：工作範圍、資料來源、操作限制、實驗步驟、驗收條件與待確認事項。
2. [architecture.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/architecture.md)：依據 README 與實際程式碼整理之系統架構與資料流。
3. [fixture.json](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/fixture.json)：無敏感資訊之教學用合成測試資料。
4. [review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/review.md)：人工／教師審查紀錄表（待審查）。

---

## 4. 實驗步驟（Step-by-Step）
1. **確認工作區與邊界**：鎖定 [Lesson-2](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2) 為唯讀參考，建立獨立產出目錄 `lab-notes/`。
2. **唯讀盤點輸入檔案**：讀取 `README.md`、`plan.md` 並確認 `app/database.py`、`app/main.py` 是否存在，記錄實際替代模組（`fetch_weather.py`、`public/app.js`）。
3. **整理架構與資料流**：於 `architecture.md` 繪製實際資料流與模組職責，確保與 `README.md` 一致。
4. **建立合成測試資料**：於 `fixture.json` 建立不含任何真實金鑰或個資的單筆合成預報樣本。
5. **建立審查紀錄並停止**：於 `review.md` 記錄待確認事項，**停止動作並等待人工／教師審查**。

---

## 5. 驗收條件（PASS Conditions）
- [x] **檔案來源可追溯**：所有引用的專案檔案與行號皆來自本次實際讀取結果。
- [x] **內容與 README 一致**：架構與技術堆疊描述與 [README.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/README.md) 及實際程式一致，並如實標註不存在的檔案。
- [x] **無秘密資料**：未讀取 `.env`，產出檔案內不含任何 API 金鑰、憑證或敏感資訊。
- [x] **無原始碼變更**：`Lesson-2/` 原始檔案與既有資料庫零改動。
- [x] **待確認事項明列**：已明確列出供審查確認後再進行下一步。

---

## 6. 待確認事項（停止等待審查）
1. **專案名稱與目錄對齊**：教材提示詞提及 `AIIS-DIC2-0921`、`app/database.py`、`app/main.py` 與 Flask，但目前工作區內的專案為 [Lesson-2](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2)（單體腳本 `fetch_weather.py` + 靜態前端，無 `app/` 目錄與 Flask）。請確認後續實驗是要「維持 `Lesson-2` 現有架構分析」，還是「在獨立目錄重構為 `app/database.py` + `app/main.py`（Flask）」？
2. **`plan.md` 內容不完整**：[Lesson-2/plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/plan.md) 目前僅有 8 行標題與概述，請確認是否需要改以 `DESIGN.md` 或 `README.md` 作為主要規格依據？
3. **後續動作授權**：目前僅完成唯讀分析與 `lab-notes/` 文件產出；是否授權進入下一階段（例如撰寫離線單元測試或安全檢查）？

