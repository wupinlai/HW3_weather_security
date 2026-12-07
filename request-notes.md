# HTTP 教學請求解析與 Flask 概念資料流

> [!NOTE]
> 本文件分析的 HTTP 請求為**固定教學範例（非真實路由）**，全程未發送任何網路請求。另依先前檢查之已確認事實，目前 [Lesson-2](file:///d:/AI%20Project/人工智慧與資料安全/HW3/Lesson-2) 專案採用靜態 JSON 架構，尚未實作 Flask 或 `/api/weather` 路由，以下 Flask 流程屬於概念教學對照。

---

## 1. 固定教學 HTTP 請求原文

```http
GET /api/weather?city=Taichung HTTP/1.1
Host: weather.example
Accept: application/json
```

---

## 2. 逐欄解析（方法、路徑、查詢參數、版本與標頭）

| 欄位類別 | 請求內容 | 說明與作用 |
| :--- | :--- | :--- |
| **HTTP 方法 (Method)** | `GET` | 表示「讀取資料」，不應對伺服器狀態造成副作用（具安全性與冪等性），因此請求通常不帶 Body。 |
| **資源路徑 (Path)** | `/api/weather` | 指定伺服器上的目標資源端點；在概念性 Flask 應用中通常對應 `@app.route("/api/weather", methods=["GET"])`。 |
| **查詢參數 (Query Parameter)** | `city=Taichung` | 以 `?` 接在路徑後方的鍵值對（Key = `city`，Value = `Taichung`），用來篩選特定城市的天氣資料。在 Flask 中可透過 `request.args.get("city")` 讀取（屬不可信外部輸入，查詢資料庫時應使用參數化查詢或白名單驗證）。 |
| **協定版本 (HTTP Version)** | `HTTP/1.1` | 指定使用 HTTP/1.1 協定進行通訊；該版本強制要求請求必須包含 `Host` 標頭，並預設支援持久連線（Keep-Alive）。 |
| **請求標頭 — 主機 (`Host`)** | `Host: weather.example` | 指定目標伺服器的主機名稱（虛擬主機識別用），讓伺服器或反向代理知道請求要導向哪一個網站／服務。 |
| **請求標頭 — 接受格式 (`Accept`)** | `Accept: application/json` | 內容協商（Content Negotiation）標頭，告知伺服器客戶端期望接收 `application/json` 格式的回應，而非 HTML 網頁。 |

---

## 3. 瀏覽器到 Flask 的概念資料流

```mermaid
sequenceDiagram
    autonumber
    participant B as 瀏覽器 (Client / JS fetch)
    participant S as WSGI / 反向代理
    participant F as Flask 路由 (@app.route("/api/weather"))
    participant D as 資料庫 / 快取 (如 SQLite)

    B->>S: GET /api/weather?city=Taichung HTTP/1.1<br/>Host: weather.example / Accept: application/json
    S->>F: 轉發 HTTP 請求至 Flask 應用
    F->>F: 讀取 request.args.get("city") -> "Taichung"<br/>進行輸入驗證 / 白名單檢查
    F->>D: 參數化查詢 Taichung 天氣資料
    D-->>F: 回傳查詢結果
    F-->>S: HTTP/1.1 200 OK<br/>Content-Type: application/json + JSON Body
    S-->>B: 回傳 JSON 回應供前端渲染
```

