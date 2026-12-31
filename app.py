"""啟動程式：選擇要用真的還是假的 AI，再打開網頁。

python app.py          使用真的 Groq（需要 .env）
python app.py --fake   使用假的 AI（不需要 key）
"""
import sys

import ai_client
import ui


def main():
    ask_fn = ai_client.make_fake_ask() if "--fake" in sys.argv else ai_client.ask_groq
    ui.build_demo(ask_fn).launch()


if __name__ == "__main__":
    main()
