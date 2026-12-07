# 人工／教師審查紀錄（Review）

## 1. 審查基本資訊
- **審查階段**：Phase 1 — 唯讀理解與實驗規劃（Planning / Scope Review）
- **產出目錄**：[lab-notes](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes)
- **目前狀態**：**已通過審查（PASS）**

---

## 2. 自我檢查（Pre-Review Checklist）
| 檢查項目 | 狀態 | 說明 |
| :--- | :--- | :--- |
| 檔案來源可追溯 | PASS | 所有引用路徑與行號皆經本次唯讀讀取確認。 |
| 內容與 README 一致 | PASS | 與 [Lesson-2/README.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/README.md) 及實際程式一致。 |
| 無秘密資料 | PASS | 未讀取 `.env` 或任何真實 API 金鑰；[fixture.json](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/fixture.json) 僅含合成教學數據。 |
| 無原始碼變更 | PASS | `Lesson-2/` 內原始檔案與既有資料庫完全未更動。 |
| 待確認事項明列 | PASS | 已於 [scope.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/lab-notes/scope.md#L56-L61) 完整列出 3 項待確認事項。 |

---

## 3. 待確認事項與處理狀態
| 編號 | 待確認事項 | 處理狀態 | 審查意見 / 決議 |
| :--- | :--- | :--- | :--- |
| **Q1** | 目前專案為 `Lesson-2`（`fetch_weather.py` + 靜態前端），不存在 `app/database.py` 與 `app/main.py`（Flask）；後續是否維持現有架構或於獨立目錄重構？ | 已確認 | 維持目前架構（`Lesson-2` 現有架構） |
| **Q2** | [Lesson-2/plan.md](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2/plan.md) 僅有 8 行草稿，是否改以 `README.md` / `DESIGN.md` 作為規格基準？ | 已確認 | OK，改以 `README.md` / `DESIGN.md` 為準 |
| **Q3** | 是否核准進入下一階段實作或驗證？ | 已確認 | OK，核准進入下一階段 |

---

## 4. 教師／使用者審查結論
- **審查結論**：`[x] 通過 (PASS)` / `[ ] 需修改 (Revise)`
- **審查日期**：`2026-12-07`
- **備註**：維持目前架構，以 `README.md` / `DESIGN.md` 為規格基準，核准進入下一階段。

