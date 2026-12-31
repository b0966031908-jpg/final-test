"""成員 4 的測試：改寫結果、提醒與錯誤情況。全部使用假的 AI，不需要 API key。"""
import pytest

import ai_client
import service

TEXT = "字" * 50
LONG_WARNING = "改寫後比原文長很多，請確認內容。"


@pytest.mark.parametrize("length, has_warning", [
    (75, False),  # 剛好 1.5 倍：不提醒
    (76, True),   # 超過 1.5 倍：要提醒
])
def test_long_rewrite_warning(length, has_warning):
    ask = ai_client.make_fake_ask(reply="改寫：" + "好" * length)
    result = service.rewrite(TEXT, "正式", ask)
    assert result["ok"] is True
    assert f"共 {length} 字" in result["message"]
    assert (LONG_WARNING in result["message"]) is has_warning


def test_only_first_three_suggestions():
    ask = ai_client.make_fake_ask(
        reply="改寫：內容\n建議：一\n建議：二\n建議：三\n建議：四"
    )
    result = service.rewrite(TEXT, "正式", ask)
    assert result["suggestions"] == ["一", "二", "三"]


def test_rewrite_keeps_paragraphs():
    ask = ai_client.make_fake_ask(reply="改寫：第一段\n\n第二段\n建議：一")
    result = service.rewrite(TEXT, "正式", ask)
    assert result["rewritten"] == "第一段\n\n第二段"
    assert "共 6 字" in result["message"]  # 換行不算字數


def test_unknown_tone():
    result = service.rewrite(TEXT, "搞笑", ai_client.make_fake_ask())
    assert result["ok"] is False
    assert result["message"] == "請選擇語氣。"


def test_ai_failure():
    ask = ai_client.make_fake_ask(error=RuntimeError("模擬網路中斷"))
    result = service.rewrite(TEXT, "正式", ask)
    assert result["ok"] is False
    assert result["message"] == "AI 暫時無法回應，請稍後再試。"


def test_reply_without_rewrite_mark():
    ask = ai_client.make_fake_ask(reply="這是沒有照格式的回覆")
    result = service.rewrite(TEXT, "正式", ask)
    assert result["ok"] is False
    assert result["message"] == "AI 回覆格式不正確，請再試一次。"
    

def test_text_too_short():
    result = service.rewrite("字" * 49, "正式", ai_client.make_fake_ask())
    assert result["ok"] is False
    assert result["message"] == "內容太短，請至少寫 50 字。"
