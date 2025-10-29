# 民宿工作日誌系統 (Guesthouse Log System)

一個為民宿業者設計的一體化營運管理平台，提供集中管理房間、設施、植栽資料，自動化生成定期維護與清潔任務，可追蹤的工作日誌與維護紀錄，以及多角色分工協作功能。

## 系統功能

### 核心功能
- **集中管理**：統一管理房間、設施、植栽資料
- **自動排程**：根據維護週期自動生成任務
- **多角色協作**：管理員、前台人員、維修人員分工協作
- **工作日誌**：完整的任務追蹤與紀錄

### 用戶角色
1. **管理員 (Admin)**
   - 系統全權設定與配置
   - 使用者與角色管理
   - 基礎資料建檔
   - 維護排程設定

2. **前台人員 (Frontend)**
   - 房間狀態管理與更新
   - 查看今日住房/退房資訊
   - 工作日誌查看與更新

3. **維修人員 (Maintenance)**
   - 設施維護任務管理
   - 植栽護理記錄
   - 工作日誌更新

## 本地開發

### 環境要求
- Python 3.8+
- pip

### 安裝步驟

1. **複製儲存庫**
```bash
git clone https://github.com/YOUR_USERNAME/guesthouse-log-system.git
cd guesthouse-log-system
```

2. **創建虛擬環境**
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows
```

3. **安裝依賴**
```bash
pip install -r requirements.txt
```

4. **初始化資料庫**
```bash
export FLASK_APP=app.py
flask init-db
```

5. **啟動應用程式**
```bash
flask run
```

應用程式將在 `http://localhost:5000` 運行。

## 測試帳號

| 角色 | 帳號 | 密碼 |
| --- | --- | --- |
| 管理員 | admin | admin |
| 前台人員 | frontend | 123 |
| 維修人員 | maintenance | 123 |

## 部署到 Render

### 前置條件
1. GitHub 帳號
2. Render 帳號（可使用 GitHub 帳號登入）

### 部署步驟

1. **上傳至 GitHub**
   - 創建新的 GitHub 儲存庫
   - 將本專案推送至 GitHub
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/guesthouse-log-system.git
   git branch -M main
   git push -u origin main
   ```

2. **在 Render 上部署**
   - 訪問 [Render](https://render.com)
   - 使用 GitHub 帳號登入
   - 點擊 **"New +"** → **"Blueprint"**
   - 連接您的 GitHub 儲存庫
   - Render 會自動偵測 `render.yaml` 並部署

3. **初始化資料庫（部署後）**
   - 在 Render 的 Web Service 中打開 Shell
   - 執行以下命令：
   ```bash
   flask init-db
   ```

### 環境變數
部署時，Render 會自動設置以下環境變數：
- `DATABASE_URL`：PostgreSQL 連線字串（由 Render 提供）
- `FLASK_ENV`：生產環境設定

## 資料庫

### 本地開發
- 使用 **SQLite** (`guesthouse.db`)

### 生產環境（Render）
- 使用 **PostgreSQL**（由 Render 提供）

### 資料庫遷移
如果從 SQLite 遷移到 PostgreSQL，Sequelize 會自動創建所有表格。

## 系統架構

```
guesthouse-log-system/
├── app.py                 # Flask 應用程式入口
├── models.py              # 資料庫模型（已整合至 app.py）
├── requirements.txt       # Python 依賴
├── render.yaml            # Render 部署配置
├── .gitignore             # Git 忽略檔案
├── templates/             # HTML 模板
│   ├── login.html         # 登入頁面
│   └── index.html         # 主應用程式頁面
├── static/                # 靜態資源（CSS、JavaScript）
└── README.md              # 本檔案
```

## 功能模組

### 已實現
- ✅ 登入/登出與會話管理
- ✅ 儀表板（顯示關鍵指標）
- ✅ 房間管理（列表與狀態追蹤）
- ✅ 工作日誌（任務列表與狀態更新）

### 開發中
- 📋 設施管理（詳細功能）
- 📋 植栽管理（詳細功能）
- 📋 系統設定（管理員配置）

### 未來功能
- 🚀 PMS 串接（如 Owlting）
- 🚀 行動應用程式（iOS/Android）
- 🚀 數據分析與報表
- 🚀 智能提醒（Email、LINE、簡訊）

## 技術棧

- **後端**：Python Flask
- **前端**：HTML5、CSS3、JavaScript
- **資料庫**：SQLite（開發）/ PostgreSQL（生產）
- **ORM**：SQLAlchemy
- **部署**：Render

## 常見問題

### Q: 如何修改登入帳號密碼？
A: 在 `app.py` 中的 `init_db()` 函數中修改初始使用者資訊。

### Q: 如何新增新的使用者？
A: 登入管理員帳號後，在系統設定中新增使用者（功能開發中）。

### Q: 如何備份資料？
A: 
- **本地**：複製 `guesthouse.db` 檔案
- **Render**：使用 Render 的資料庫備份功能

### Q: 如何更新應用程式？
A: 將更新推送至 GitHub，Render 會自動重新部署。

## 支援與反饋

如有問題或建議，請提交 Issue 或 Pull Request。

## 授權

本專案為民宿營運管理系統，版權所有。

---

**版本**：1.0  
**最後更新**：2025年10月28日
