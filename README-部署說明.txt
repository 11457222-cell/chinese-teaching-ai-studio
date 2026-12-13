三個 Streamlit 工具部署檔案

資料夾內容：
- listening-speaking/app.py：真實情境聽說訓練器
- character-learning/app.py：漢字混淆診斷器
- cultural-pragmatics/app.py：文化語用情境設計器

每個資料夾都有自己的 requirements.txt。

部署前：
1. 將 streamlit 資料夾完整上傳到 GitHub 專案根目錄。
2. 在 Streamlit Community Cloud 使用 GitHub 登入。
3. 三個工具分別建立一個 App，Repository 選 chinese-teaching-ai-studio，Branch 選 main。
4. Main file path 分別設定：
   streamlit/listening-speaking/app.py
   streamlit/character-learning/app.py
   streamlit/cultural-pragmatics/app.py
5. 部署成功後複製每個 App 的網址，再回到 index.html 更新 TOOL 06、07、08 的連結。
