from ai_client import fake_ai


def test_fake_ai_reply_format():
    reply = fake_ai("這是一段自傳", "正式")
    assert reply.startswith("改寫：")
    assert "建議：" in reply