# 🚀 Replit 快速開始指南（5分鐘內上線）

## 📋 **簡單 3 步**

### **步驟 1：訪問 Replit 並創建帳號**

1. 打開 https://replit.com
2. 點擊 **"Sign up"**
3. 使用 GitHub、Google 或 Email 註冊

### **步驟 2：上傳檔案**

1. 登入後，點擊 **"Create Repl"**
2. 選擇 **"Python"**
3. 命名為 `guesthouse-log-system`
4. 點擊 **"Create Repl"**
5. 在左側檔案面板中：
   - 點擊 **"Upload"** 圖示
   - 上傳本 ZIP 檔案中的所有檔案
   - 或拖放檔案到編輯器

### **步驟 3：運行應用程式**

1. 打開終端（底部）
2. 執行以下命令：

```bash
pip install -r requirements.txt
export FLASK_APP=app.py
flask init-db
python3 -m flask run --host=0.0.0.0 --port=5000
```

3. 等待應用程式啟動
4. 點擊右側的預覽窗口或 **"Open in new tab"**
5. 您應該看到登入頁面

---

## 🔐 **登入帳號**

| 角色 | 帳號 | 密碼 |
| :--- | :--- | :--- |
| 管理員 | admin | admin |
| 前台 | frontend | 123 |
| 維修 | maintenance | 123 |

---

## 🌐 **分享您的應用程式**

1. 應用程式運行時，點擊 **"Share"** 按鈕
2. 複製生成的 URL
3. 分享給其他人

---

## ⚠️ **重要提示**

- **免費層級**：關閉 Replit 標籤頁後應用程式會停止
- **升級 Pro**（可選）：$7/月 可保持 24/7 運行
- **資料保存**：重啟 Repl 後資料會丟失（使用 SQLite）

---

## 📖 **詳細指南**

查看 `REPLIT_DEPLOYMENT.md` 獲取完整的部署指南和常見問題解答。

---

**祝您使用愉快！** 🎉
