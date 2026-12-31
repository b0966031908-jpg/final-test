"""介面：只負責 Gradio 畫面，把輸入交給應用邏輯，再把結果顯示出來。"""
import gradio as gr

import service
from config import TONES


def build_demo(ask_fn):
    """建立網頁。ask_fn 是 AI 函式，由 app.py 傳進來。"""

    def on_click(text, tone):
        result = service.rewrite(text, tone, ask_fn)
        suggestions = "\n".join(
            f"{number}. {item}"
            for number, item in enumerate(result["suggestions"], start=1)
        )
        return result["message"], result["rewritten"], suggestions

    with gr.Blocks(title="AI 自傳修飾小幫手") as demo:
        gr.Markdown("使用說明：貼上自傳或申請動機，選擇語氣，再按「開始改寫」。")
        gr.Markdown("# AI 自傳修飾小幫手")
        text_box = gr.Textbox(label="原文", lines=10, placeholder="請貼上自傳或申請動機")
        tone_box = gr.Dropdown(label="語氣", choices=TONES, value=None)
        button = gr.Button("開始改寫", variant="primary")
        message_box = gr.Textbox(label="訊息", interactive=False)
        rewritten_box = gr.Textbox(label="改寫結果", lines=10, interactive=False)
        suggestion_box = gr.Textbox(label="修改建議", lines=3, interactive=False)

        button.click(
            on_click,
            inputs=[text_box, tone_box],
            outputs=[message_box, rewritten_box, suggestion_box],
        )

    return demo