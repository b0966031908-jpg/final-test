"""應用邏輯：檢查輸入、計算字數、整理 AI 的回覆、決定要顯示的訊息。

AI 函式由外面傳進來（ask_fn），所以這裡不認識 Groq，也不認識 Gradio。
"""
import logging

from config import LONG_RATIO, MAX_LENGTH, MIN_LENGTH, SUGGESTION_COUNT, TONES

REWRITE_MARK = "改寫："
SUGGESTION_MARK = "建議："


def count_chars(text):
    """計算字數，不算空白和換行。"""
    return len("".join(text.split()))


def parse_reply(reply):
    """把 AI 的回覆整理成（改寫結果, 建議清單）；格式不正確時回傳 None。"""
    _, mark, body = (reply or "").partition(REWRITE_MARK)
    if not mark:
        return None

    rewritten_lines = []
    suggestions = []
    for line in body.splitlines():
        clean = line.strip()
        if clean.startswith(SUGGESTION_MARK):
            content = clean[len(SUGGESTION_MARK):].strip()
            if content:
                suggestions.append(content)
        elif not suggestions:
            rewritten_lines.append(line)

    rewritten = "\n".join(rewritten_lines).strip()
    if not rewritten:
        return None
    return rewritten, suggestions[:SUGGESTION_COUNT]


def _result(ok, message, rewritten="", suggestions=None):
    return {
        "ok": ok,
        "message": message,
        "rewritten": rewritten,
        "suggestions": suggestions or [],
    }


def rewrite(text, tone, ask_fn):
    """改寫自傳。ask_fn(text, tone) 是 AI 函式，可以是真的或假的。"""
    text = (text or "").strip()
    original_count = count_chars(text)

    if original_count == 0:
        return _result(False, "請先貼上自傳內容。")
    if original_count < MIN_LENGTH:
        return _result(False, f"內容太短，請至少寫 {MIN_LENGTH} 字。")
    if original_count > MAX_LENGTH:
        return _result(False, f"內容太長，請在 {MAX_LENGTH} 字以內。")
    if tone not in TONES:
        return _result(False, "請選擇語氣。")

    try:
        reply = ask_fn(text, tone)
    except Exception as error:
        # 只記錄錯誤種類，方便在終端機找原因
        logging.warning("AI 呼叫失敗：%s", type(error).__name__)
        return _result(False, "AI 暫時無法回應，請稍後再試。")

    parsed = parse_reply(reply)
    if parsed is None:
        return _result(False, "AI 回覆格式不正確，請再試一次。")

    rewritten, suggestions = parsed
    new_count = count_chars(rewritten)
    message = f"改寫完成，共 {new_count} 字。"
    if new_count > original_count * LONG_RATIO:
        message += "改寫後比原文長很多，請確認內容。"
    message += "送出前請再自己讀一遍。" 
    return _result(True, message, rewritten, suggestions)
