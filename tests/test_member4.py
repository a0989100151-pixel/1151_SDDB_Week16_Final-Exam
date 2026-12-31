from llm_client import fake_llm
from service import process_autobiography


def test_invalid_tone():
    status, *_ = process_autobiography("字" * 60, "搞笑", fake_llm)
    assert status == "請選擇語氣。"
