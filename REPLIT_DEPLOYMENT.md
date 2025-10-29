# 民宿工作日誌系統 - Replit 部署指南

本指南將逐步引導您在 Replit 上部署民宿工作日誌系統。

## 🎯 **Replit 的優勢**

✅ **完全免費** - 無需信用卡  
✅ **無限制使用** - 無時間限制  
✅ **自動部署** - 無需複雜配置  
✅ **網頁 IDE** - 直接在瀏覽器中編輯程式碼  
✅ **內置終端** - 執行命令和調試  
✅ **分享功能** - 輕鬆分享您的應用程式  

## 📋 **前置條件**

1. **Replit 帳號**
   - 訪問 [Replit](https://replit.com)
   - 點擊 **"Sign up"**
   - 可使用 GitHub、Google 或 Email 註冊

2. **本專案檔案**
   - 已準備好的部署檔案包

## 🚀 **部署步驟**

### **步驟 1：創建 Replit 帳號**

1. 訪問 [Replit](https://replit.com)
2. 點擊 **"Sign up"**
3. 選擇您的註冊方式：
   - **GitHub**（推薦）
   - **Google**
   - **Email**
4. 完成註冊

### **步驟 2：創建新 Repl**

1. 登入 Replit
2. 點擊 **"Create Repl"** 或 **"+"** 按鈕
3. 選擇 **"Import from GitHub"**（如果您已上傳至 GitHub）
   - 或選擇 **"Python"** 並手動上傳檔案

#### **選項 A：從 GitHub 導入（推薦）**

1. 點擊 **"Import from GitHub"**
2. 連接您的 GitHub 帳號
3. 搜尋 `guesthouse-log-system`
4. 點擊 **"Import"**
5. Replit 會自動設置環境

#### **選項 B：手動上傳檔案**

1. 點擊 **"Python"** 創建新 Python Repl
2. 命名為 `guesthouse-log-system`
3. 點擊 **"Create Repl"**
4. 在左側檔案面板中：
   - 點擊 **"Upload"** 圖示
   - 上傳所有檔案（或拖放）
5. 確保上傳以下檔案：
   - `app.py`
   - `requirements.txt`
   - `templates/` 目錄
   - `static/` 目錄

### **步驟 3：安裝依賴**

1. 在 Replit 中打開終端（底部）
2. 執行以下命令：

```bash
pip install -r requirements.txt
```

3. 等待安裝完成（通常 1-2 分鐘）

### **步驟 4：初始化資料庫**

1. 在終端中執行：

```bash
export FLASK_APP=app.py
flask init-db
```

2. 您應該看到：
```
Initialized the database.
```

### **步驟 5：啟動應用程式**

#### **方式 A：使用 Replit 的 Run 按鈕（推薦）**

1. 點擊頂部的 **"Run"** 按鈕
2. Replit 會自動執行 `.replit` 中定義的命令
3. 您應該看到：
```
* Running on http://0.0.0.0:5000
```

#### **方式 B：手動執行**

1. 在終端中執行：

```bash
python3 -m flask run --host=0.0.0.0 --port=5000
```

### **步驟 6：訪問應用程式**

1. 當應用程式運行時，Replit 會在右側顯示預覽窗口
2. 或者，點擊 **"Open in new tab"** 在新標籤頁打開
3. 您應該看到登入頁面

### **步驟 7：登入應用程式**

使用以下帳號登入：

| 角色 | 帳號 | 密碼 |
| :--- | :--- | :--- |
| **管理員** | admin | admin |
| **前台人員** | frontend | 123 |
| **維修人員** | maintenance | 123 |

---

## 🌐 **分享您的應用程式**

### **獲取公開 URL**

1. 應用程式運行時，點擊 **"Share"** 按鈕
2. 複製生成的公開 URL（例如：`https://guesthouse-log-system.username.repl.co`）
3. 分享此 URL 給其他人

### **保持應用程式運行**

- **免費層級**：應用程式在您關閉 Replit 標籤頁後會停止
- **升級至 Replit Pro**（可選）：保持應用程式 24/7 運行

---

## 🔧 **常見問題**

### Q: 應用程式無法啟動

**A**: 檢查以下幾點：
1. 確保已執行 `pip install -r requirements.txt`
2. 確保已執行 `flask init-db`
3. 查看終端中的錯誤訊息
4. 確保 `app.py` 和 `requirements.txt` 在根目錄

### Q: 登入失敗

**A**: 
1. 確保已執行 `flask init-db`
2. 確保使用正確的帳號和密碼（見上表）
3. 清除瀏覽器快取並重新載入

### Q: 資料無法保存

**A**: 
- Replit 的免費層級使用臨時儲存
- 重啟 Repl 時資料會丟失
- 升級至 Replit Pro 或使用外部資料庫（如 MongoDB Atlas）

### Q: 應用程式很慢

**A**:
- Replit 免費層級的資源有限
- 升級至 Replit Pro 以獲得更好的性能
- 或改用 Railway 或其他平台

### Q: 如何修改程式碼？

**A**:
1. 在 Replit 編輯器中修改檔案
2. 儲存檔案（Ctrl+S 或 Cmd+S）
3. 點擊 **"Run"** 重新啟動應用程式

### Q: 如何新增新使用者？

**A**:
1. 修改 `app.py` 中的 `init_db()` 函數
2. 添加新使用者資訊
3. 重新執行 `flask init-db`

---

## 📊 **Replit 免費層級限制**

| 功能 | 限制 |
| :--- | :--- |
| **儲存空間** | 5GB |
| **運行時間** | 無限制（但標籤頁關閉後停止） |
| **CPU** | 共享資源 |
| **記憶體** | 512MB |
| **頻寬** | 無限制 |

---

## 💡 **優化建議**

### 1. **升級至 Replit Pro**（可選）
- 費用：$7/月
- 優勢：
  - 24/7 應用程式運行
  - 更多儲存空間
  - 更好的性能
  - 優先支援

### 2. **使用外部資料庫**（可選）
- 改用 MongoDB Atlas（免費層級）
- 改用 Firebase（免費層級）
- 這樣即使 Repl 重啟也能保存資料

### 3. **添加自訂網域**（可選）
- 購買網域名稱
- 在 Replit 中配置自訂網域

---

## 🎓 **進階功能**

### **在 Replit 中修改程式碼**

1. 點擊左側的檔案
2. 點擊要編輯的檔案
3. 在編輯器中修改
4. 儲存（Ctrl+S）
5. 重新執行應用程式

### **查看應用程式日誌**

1. 打開終端
2. 查看輸出訊息
3. 調試錯誤

### **使用 Replit 的資料庫功能**

1. 點擊左側的 **"Database"** 圖示
2. 選擇 **"Create Database"**
3. 選擇 **"PostgreSQL"** 或 **"MongoDB"**
4. 連接到您的應用程式

---

## 📞 **支援**

- **Replit 文檔**：https://docs.replit.com
- **Replit 社群**：https://replit.com/community
- **本專案 Issue**：在 GitHub 上提交 Issue

---

## ✅ **部署檢查清單**

- [ ] 已創建 Replit 帳號
- [ ] 已創建新 Repl（Python）
- [ ] 已上傳所有檔案
- [ ] 已執行 `pip install -r requirements.txt`
- [ ] 已執行 `flask init-db`
- [ ] 已點擊 **"Run"** 啟動應用程式
- [ ] 已訪問應用程式 URL
- [ ] 已使用測試帳號成功登入
- [ ] 已複製公開 URL 分享

---

**祝您部署順利！** 🚀

如有任何問題，請參考本指南或聯絡 Replit 支援。
