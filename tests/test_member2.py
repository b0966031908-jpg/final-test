from ai_client import make_fake_ask
from service import rewrite


def test_success_message_has_reminder():
    text = "我" * 60
    fake_ask = make_fake_ask(reply=f"改寫：{text}\n建議：可以補充例子。")

    result = rewrite(text, "正式", fake_ask)

    assert result["ok"] is True
    assert result["message"] == "改寫完成，共 60 字。送出前請再自己讀一遍。"