from llm_client import fake_llm
from service import process_autobiography


def test_success_message():
    status, result, suggestions = process_autobiography("我" * 60, "熱情", fake_llm)
    assert status.startswith("改寫完成")
    assert status.endswith("送出前請再自己讀一遍。")