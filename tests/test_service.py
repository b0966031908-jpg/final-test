import ai_client
import config
import service


def test_rewrite_success_with_fake_ai():
    text = "我是一名資訊管理學系學生，" + "具備系統維運與團隊合作經驗。" * 8
    fake_ask = ai_client.make_fake_ask()

    result = service.rewrite(text, config.TONES[0], fake_ask)

    assert result["ok"] is True
    assert result["message"].startswith("改寫完成，共 ")
    assert "假的 AI 示範" in result["rewritten"]
    assert len(result["suggestions"]) == config.SUGGESTION_COUNT


def test_rewrite_blank_text():
    called = False

    def should_not_call(text, tone):
        nonlocal called
        called = True
        return ""

    result = service.rewrite("   \n\t  ", config.TONES[0], should_not_call)

    assert result["ok"] is False
    assert result["message"] == "請先貼上自傳內容。"
    assert called is False


def test_rewrite_too_short():
    result = service.rewrite("字數太少", config.TONES[0], ai_client.make_fake_ask())

    assert result["ok"] is False
    assert result["message"] == f"內容太短，請至少寫 {config.MIN_LENGTH} 字。"


def test_rewrite_ai_error_handled():
    text = "我是一名資訊管理學系學生，" + "具備系統維運與團隊合作經驗。" * 8
    failing_ask = ai_client.make_fake_ask(error=RuntimeError("timeout"))

    result = service.rewrite(text, config.TONES[0], failing_ask)

    assert result["ok"] is False
    assert result["message"] == "AI 暫時無法回應，請稍後再試。"
