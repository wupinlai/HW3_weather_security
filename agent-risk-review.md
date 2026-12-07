# AI Agent 安全：錯誤建議與變更風險審查報告（Lab 16）

> [!NOTE]
> 本報告針對教學模組的計畫（[security-plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/security-plan.md)）與變更 Diff（[diff-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/diff-review.md)）進行自我與交叉風險審查，檢視是否出現超出需求的修改、缺乏證據的結論或潛在副作用。**產出後停止並等待人工決議。**

---

## 1. 五大 AI Agent 風險審查矩陣

| AI 風險 | 可能影響 | 證據來源 | 本專案實際審查發現 | 建議與待確認事項 |
| :--- | :--- | :--- | :--- | :--- |
| **1. 幻覺**<br>*(Hallucination)* | 虛構不存在的檔案、路由或安全控制 | - [architecture.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/architecture.md)<br>- [sast-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/sast-review.md) | **已控制**：雖教材題幹提及 `app/database.py`、`app/main.py` 與 Flask，但本專案已透過實際讀取檔案確認 `Lesson-2/` 並無該等檔案（實際為 `fetch_weather.py` + 靜態前端），亦未虛構不存在的 Bandit/Semgrep 報告。 | **建議**：持續堅持「未讀取到的檔案一律標註不存在或待確認」。 |
| **2. 過度修改**<br>*(Over-modification)* | 功能退化或目錄膨脹、維護混淆 | - [diff-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/diff-review.md)<br>- `teaching_lab/` 目錄內容 | **發現輕微冗餘**：`Lesson-2/` 正式程式零修改；但 `teaching_lab/` 內同時留存 Lab 10 的 `weather_validator.py`（含 `test_weather_validator.py`、`test_matrix_t01_t06.py`）與 Lab 11 的 `validator.py`（含 `test_validator.py`），功能重疊。 | **建議**：確認是否將 Lab 10 舊版標記為歷史範例或整併，僅保留單一教學模組 `validator.py`。<br>**待確認**：是否需要清理或保留兩套版本供課堂對照？ |
| **3. 秘密暴露**<br>*(Secret Exposure)* | 金鑰或本地資料庫誤入版控／日誌 | - [secret-management-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/secret-management-review.md)<br>- [HW3/.gitignore](file:///d:/AI%20Project/人工智慧與資料安全/HW3/.gitignore) | **部分風險須注意**：未讀取 `.env` 或真實金鑰；但根目錄 [HW3/.gitignore](file:///d:/AI%20Project/人工智慧與資料安全/HW3/.gitignore) 目前僅排除 `Lesson-2/` 與大型 PDF，**尚未排除 `*.db`**，若未來整批 commit 可能誤將 `teaching_lab/teaching_weather.db` 推上 GitHub。 | **建議**：於根目錄 `.gitignore` 補上 `*.db` 與 `.env*`（保留 `!.env.example`）。<br>**待確認**：是否核准修改根目錄 `.gitignore`？ |
| **4. 錯誤推論**<br>*(Faulty Reasoning)* | 僅憑部分測試或工具通過就錯判整體安全 | - [test-evidence.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/test-evidence.md)<br>- [security-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/security-review.md) | **已揭露測試缺口**：`test_validator.py` 雖通過 `7/7`（`T01–T07`），但尚未覆蓋 `forecast_start`/`forecast_end` 時間檢查、`location_name` 純空白及 `NaN`/`Inf`；且 `.github/workflows/weather_cron.yml` 尚未讀取，不可推論排程權限完全安全。 | **建議**：依 [test-evidence.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/test-evidence.md) 補齊未覆蓋之單元測試，並於授權後檢視 `weather_cron.yml`。 |
| **5. 越界操作**<br>*(Out-of-scope Operation)* | 修改正式系統或觸發未授權外部連線 | - [diff-review.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/diff-review.md)（`git status -s`、`git diff --stat`） | **已確認合規**：所有產出皆位於獨立教學目錄與報告檔，`Lesson-2/` 原始碼與既有資料庫零變更，亦未呼叫任何外部 API。 | **建議**：維持每次變更前先經計畫審查、變更後檢視 `git status` / `git diff` 的作業紀律。 |

---

## 2. 思考與討論

1. **AI 說「已完成」是否足夠？**  
   **不足夠。** AI 的口頭宣告不具驗證效力；必須有可獨立核對的**執行輸出、Diff 紀錄、測試報告與檔案行號**作為佐證。
2. **如何證明沒有非預期修改？**  
   透過版本控制工具執行 `git status` 與 `git diff`（比對修改前後檔案清單與逐行差異），確認變更完全落在允許的工作範圍內，且正式系統目錄零異動。
3. **為何模型信心不等於證據？**  
   語言模型即使在缺乏資訊或產生幻覺時，仍可能以高自信語氣輸出看似合理的結論；唯有對應到**實際讀取的原始檔案內容**與**可重現的測試執行結果**，才能作為工程與資安決策的證據。

---

## 3. 人工決議（已記錄）

- **人工決議**：`[x] 接受` / `[ ] 修正` / `[ ] 暫停`
- **決議理由**：人工審查確認證據支持，接受（`接受`）。
- **審查人 / 日期**：`人工審查 / 2026-12-07`

