# 華語教學工具實驗室（第一版）

本專案包含一個 GitHub Pages 整合首頁、五個獨立 HTML 工具，以及三個可部署至 Streamlit Community Cloud 的 Python 工具。

## 專案結構

```text
chinese-teaching-ai-studio/
├── index.html
├── css/
│   └── style.css
├── tools/
│   ├── vocabulary-slides.html
│   ├── grammar-slides.html
│   ├── visual-generator.html
│   ├── textbook-database.html
│   └── information-gap.html
├── streamlit/
│   ├── listening-speaking/
│   │   ├── app.py
│   │   └── requirements.txt
│   ├── character-learning/
│   │   ├── app.py
│   │   └── requirements.txt
│   └── cultural-pragmatics/
│       ├── app.py
│       └── requirements.txt
└── README.md
```

## 一、在電腦預覽 HTML

1. 解壓縮專案 ZIP。
2. 開啟 `index.html`。
3. 點選工具卡片即可進入五個 HTML 工具。
4. HTML 工具目前以瀏覽器端 JavaScript 模板產生初稿，不需要 API 金鑰。

## 二、部署整合首頁與五個 HTML 工具（GitHub Pages）

1. 登入 GitHub，建立一個新的 Repository，例如 `chinese-teaching-ai-studio`。
2. 將本專案內的 `index.html`、`css`、`tools`、`README.md` 上傳至 Repository 根目錄。
3. 進入 Repository 的 **Settings → Pages**。
4. 在 Build and deployment 選擇 **Deploy from a branch**。
5. Branch 選 `main`，資料夾選 `/ (root)`，按 Save。
6. 等待 GitHub Pages 部署完成，網址通常會是：
   `https://你的GitHub帳號.github.io/chinese-teaching-ai-studio/`

注意：請將首頁的三個 Streamlit 卡片網址，替換成你部署完成後各自的 Streamlit 網址。

## 三、Streamlit Cloud 是什麼？如何部署三個 Python 工具？

Streamlit Community Cloud 可將 GitHub 上的 Python 程式部署成網頁應用程式。每個工具可分別建立一個 App。

1. 先把整個專案（包含 `streamlit` 資料夾）上傳到 GitHub。
2. 前往 https://share.streamlit.io/ ，使用 GitHub 帳號登入並授權。
3. 選擇 **Create app**。
4. Repository 選你的專案，Branch 選 `main`。
5. Main file path 分別填入：
   - `streamlit/listening-speaking/app.py`
   - `streamlit/character-learning/app.py`
   - `streamlit/cultural-pragmatics/app.py`
6. 點選 Deploy。Streamlit 會依各工具資料夾內的 `requirements.txt` 安裝套件。
7. 部署成功後，複製三個 App 的網址。
8. 回到 `index.html`，把 TOOL 06、07、08 的 `https://share.streamlit.io/` 替換成各自的實際網址，再將修改推送到 GitHub。

官方入口與說明：
- Streamlit Community Cloud： https://share.streamlit.io/
- Streamlit 部署文件： https://docs.streamlit.io/deploy/streamlit-community-cloud

## 四、第一版功能與限制

- TOOL 01–05：可輸入資料並產生教學草稿或提示詞。
- TOOL 06–08：可產生情境教學草稿、比較框架與練習任務。
- 教材等級查詢不會自行編造 TBCL 等級；未核實資訊會標示「待查證」。
- 目前尚未串接外部 AI API、語音辨識或線上資料庫。此版本的重點是先完成可操作、可部署的八工具架構。
- 所有生成內容都應由教師依教材、程度與實際語境檢核。

## 五、建議下一階段

1. 實際部署後，將三個 Streamlit 網址回填首頁。
2. 測試手機與桌面版版面、每個按鈕及所有連結。
3. 增加教師可編輯、下載或匯出工作單的功能。
4. 為教材比對工具補上可追溯的官方資料來源與人工核對欄位。
5. 若要串接 AI API，請使用安全後端或 Streamlit Secrets，絕不可將 API 金鑰寫在公開 HTML 或 GitHub 檔案中。
