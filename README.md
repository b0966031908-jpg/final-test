# AI 自傳修飾小幫手

貼上一段自傳或申請動機（50–800 字），選擇語氣，系統會請 AI 改寫成更通順的版本，並給最多 3 條修改建議。

## 執行步驟

需要 Python 3.10 以上。如果 `python` 不能用，Windows 改用 `py`，Mac 改用 `python3`。

1. 安裝套件

   ```
   python -m pip install -r requirements.txt
   ```

2. 先用假的 AI 試跑（不需要 API key）

   ```
   python app.py --fake
   ```

   打開終端機顯示的網址，通常是 http://127.0.0.1:7860 。要停止時按 Ctrl + C。

3. 使用真的 AI：把 `.env.example` 複製一份，改名為 `.env`，填入自己的 Groq API key，再執行

   ```
   python app.py
   ```

`.env` 已經被 `.gitignore` 排除，請不要把 API key 寫進程式或 commit。

## 分工表

| 成員編號 | 姓名 | 學號 | GitHub 帳號 |
| --- | --- | --- | --- |
| 成員 1（組長） | | | |
| 成員 2 | | | |
| 成員 3 | | | |
| 成員 4 | | | |
