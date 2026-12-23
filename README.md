# BioLab 2D 卡通探索遊戲（Gradio + Python）

## 功能
- Q版研究員角色、實驗室遊戲地圖、發光樣本標記
- 方向鍵/WASD 與網頁按鈕雙操作
- E 或空白鍵掃描收集
- 五個生物科技關卡、知識卡、問答、計分與最終結算
- Python 後端管理關卡、收集狀態與分數
- 原創 PNG 場景/角色圖示及 WAV 音效素材

## Google Colab 執行
1. 把整個資料夾上傳到 Google Drive。
2. Colab 新增筆記本，掛載 Drive，切換到本資料夾。
3. 執行：
   ```python
   !pip install -r requirements.txt
   !python app.py
   ```
4. 點選 Gradio 顯示的 `gradio.live` 網址。
5. 鍵盤操作若無反應，先點一下遊戲頁面空白處再按方向鍵。

## 本機執行
```bash
pip install -r requirements.txt
python app.py
```

## GitHub 開源參考與改作說明
本專題參考以下公開程式與官方文件的 Gradio HTML 遊戲/前端自訂概念，沒有整份複製其程式碼：
- akhaliq/gradio-game（Gradio HTML 遊戲介面概念）：https://huggingface.co/spaces/akhaliq/gradio-game
- Gradio 官方 Custom CSS and JS 指南：https://www.gradio.app/guides/custom-CSS-and-JS

本專題自行撰寫 Python 任務狀態、移動、樣本收集、題目判斷、計分及換關邏輯；遊戲畫面與素材亦為本專題重新設計。引用/參考前請再依來源頁面實際 LICENSE 條款標示，勿將參考專案宣稱為自己原創。

## 操作流程
輸入姓名 → 開始 → 使用方向鍵/WASD 移動到發光樣本 → E/空白鍵或掃描按鈕 → 作答 → 下一關。五關完成，答對每題100分，最高500分。
