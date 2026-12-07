# SAST 靜態安全分析：判讀與防禦性審查表（Lab 15）

> [!IMPORTANT]
> **事實查核說明**：經搜尋工作區（`*sast*`、`*bandit*`、`*semgrep*`），目前尚未找到教師提供的 Bandit / Semgrep SAST 報告檔案。因此本報告**不虛構工具告警輸出**，而是依 [Lesson-2](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2) 設計文件與已檢視原始碼，對照常見 SAST 規則類別整理防禦性審查表，並嚴格區分「**已確認**（具原始碼證據）」與「**待確認**（待補齊 SAST 報告）」。**不重現漏洞、不提供攻擊方式、不執行外部測試。**

---

## 1. SAST 判讀矩陣與工作流程

```text
原始碼 / 設計文件 ──▶ SAST 報告 ──▶ 人工判讀（核對證據） ──▶ 最小修正計畫 ──▶ RE-SCAN ──▶ VERIFY（功能測試 + 證據）
```

| 告警狀態 | 意義 | 下一步 |
| :--- | :--- | :--- |
| **待確認** | 只有工具告警或尚缺報告 | 核對設計證據與原始碼上下文 |
| **已確認** | 原始碼／設計證據支持問題存在 | 提出最小安全修正計畫 |
| **誤報 (False Positive)** | 證據不支持（例如已有參數化查詢保護） | 記錄判讀理由並結案 |
| **已改善** | 修正後經 `RE-SCAN` 與功能測試通過 | 保存修正前後對照證據 |

---

## 2. 防禦性審查表（依規則類別、位置、風險、證據與建議）

| 對應工具 / 規則類別 | 檔案位置 | 風險類別 | 狀態 | 證據（已檢視內容） | 防禦性改善建議 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Bandit `B608` 類別**<br>*(SQL Injection 檢查)* | [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L305-L318)<br>[load_sample.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/teaching_lab/load_sample.py#L59-L73) | 資料完整性 / SQL 注入 | **已確認無風險（安全控制存在）** | 兩處皆使用 `?` 參數化查詢 `INSERT ... VALUES (?, ...)`，未以字串拼接 SQL。 | 維持參數化查詢規範；若未來掃描器誤報，可附此行號證據標記為「誤報」。 |
| **Bandit `B113` 類別**<br>*(Requests 缺少 Timeout)* | [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L135)<br>[fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L167) | 可用性 / 連線無限阻塞 | **已確認無風險（安全控制存在）** | `requests.get(...)` 皆已設定 `timeout=15` 與 `timeout=10`。 | 維持設定，並於設計文件明訂所有外部請求皆須設定逾時上限。 |
| **Bandit `B105/B106` 類別**<br>*(硬編碼密碼/金鑰)* | [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L44)<br>[.env.example](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/.env.example#L3) | 秘密保護 | **已確認無硬編碼** | 程式透過 `os.getenv("CWA_API_KEY", "")` 讀取；`.env.example` 僅含佔位符 `YOUR_CWA_API_KEY_HERE`。 | 維持環境變數隔離（注意 `B105` 可能對比對佔位符字串發出誤報，須人工判讀）。 |
| **例外日誌敏感資訊外洩風險** | [fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L128-L146)<br>[fetch_weather.py](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/fetch_weather.py#L165-L190) | 敏感資訊揭露 | **已確認（須改善）** | 請求將 `Authorization` 放於 `params`，而 `except Exception as e:` 直接記錄 `{e}`，若例外訊息含完整 URL 則有日誌洩漏金鑰風險。 | 於記錄日誌前遮罩 URL 中的 `Authorization` 參數，並改用固定錯誤分類紀錄（參考 [error-contract.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/error-contract.md)）。 |
| **Semgrep `innerHTML` 類別**<br>*(DOM XSS 潛在風險)* | [public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js#L203-L213)<br>[public/app.js](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/public/app.js#L432-L447) | 輸入驗證 / 前端安全 | **已確認（須改善）** | 前端使用 `innerHTML` 直接插入來自 `weather.json` 的欄位字串（`w.title`、`w.description`、`forecast.wx` 等），缺少 HTML 跳脫處理。 | 建議將純文字欄位改以 `textContent` 賦值，或先經過嚴格 HTML Escape 函式處理後再插入 DOM。 |
| **Bandit / Semgrep 實際掃描報告** | 全專案（含 `.github/workflows/weather_cron.yml`） | 整體靜態規則覆蓋 | **待確認** | 工作區尚未存在教師提供之 SAST 教學報告檔，亦尚未檢視 `weather_cron.yml`。 | 取得教師 SAST 教學報告或於授權後執行 Bandit / Semgrep 掃描，再補齊實際告警條目與行號。 |

---

## 3. 思考問題解答

1. **告警數量少就安全嗎？**  
   **否。** 告警數量少可能只是規則集未涵蓋該語言／框架（例如只跑 Python 的 Bandit 就不會抓到 JavaScript 的 `innerHTML` 問題），或是設計層級的權限、邏輯與設定錯誤（SAST 工具無法理解業務授權邊界）。
2. **誤報（False Positive）與漏報（False Negative）如何影響風險判斷？**  
   - **誤報過多**會造成工程師疲乏（Alert Fatigue），進而忽略真正的高風險問題；  
   - **漏報**則會產生「安全假象」，讓實際漏洞未被發現；因此工具結果必須搭配**人工判讀與可追溯證據**。
3. **`RE-SCAN` 結果與功能測試為何都重要？**  
   - **`RE-SCAN`** 確認原本的安全告警確實消除，且修正過程中沒有引入新的靜態風險；  
   - **功能測試**（如單元測試 `T01–T07`）確認安全修正沒有破壞原有業務邏輯與系統可用性，兩者缺一不可。

