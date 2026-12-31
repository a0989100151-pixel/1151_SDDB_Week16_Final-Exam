import re
from config import MAX_CHARS, MAX_SUGGESTIONS, MIN_CHARS, TONES


def count_effective_chars(text: str) -> int:
    return len(re.sub(r"\s+", "", text or ""))


def parse_ai_response(raw: str):
    if not raw or "改寫：" not in raw:
        return None, [], "AI 回覆格式不正確，請再試一次。"

    after_marker = raw.split("改寫：", 1)[1]
    lines = after_marker.splitlines()

    rewrite_lines = []
    suggestions = []
    in_suggestions = False

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("建議："):
            in_suggestions = True
            item = stripped.removeprefix("建議：").strip()
            if item and len(suggestions) < MAX_SUGGESTIONS:
                suggestions.append(item)
        elif not in_suggestions:
            rewrite_lines.append(line)

    rewrite_text = "\n".join(rewrite_lines).strip()
    if not rewrite_text:
        return None, [], "AI 回覆格式不正確，請再試一次。"

    return rewrite_text, suggestions, None


def process_autobiography(text: str, tone: str, ai_caller):
    if not text or not text.strip():
        return "請先貼上自傳內容。", "", ""

    orig_len = count_effective_chars(text)
    if orig_len < MIN_CHARS:
        return "內容太短，請至少寫 50 字。", "", ""
    if orig_len > MAX_CHARS:
        return "內容太長，請在 800 字以內。", "", ""
    if tone not in TONES:
        return "請選擇語氣。", "", ""

    try:
        raw_reply = ai_caller(text, tone)
    except Exception:
        return "AI 暫時無法回應，請稍後再試。", "", ""

    rewrite_text, suggestions, err = parse_ai_response(raw_reply)
    if err:
        return err, "", ""

    new_len = count_effective_chars(rewrite_text)
    status = f"改寫完成，共 {new_len} 字。"
    if orig_len > 0 and new_len > orig_len * 1.5:
        status += "改寫後比原文長很多，請確認內容。"
    status += "送出前請再自己讀一遍。"

    suggestions_text = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(suggestions))
    return status, rewrite_text, suggestions_text
