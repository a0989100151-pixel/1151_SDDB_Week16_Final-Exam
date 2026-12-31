from llm_client import fake_llm
from service import process_autobiography


def test_success():
    status, *_ = process_autobiography("字" * 60, "正式", fake_llm)
    assert status.startswith("改寫完成")
    assert "送出前請再自己讀一遍。" in status
