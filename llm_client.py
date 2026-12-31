import os
from dotenv import load_dotenv
from groq import Groq
from config import MODEL_NAME

load_dotenv()


def build_prompt(text: str, tone: str) -> str:
    return (
        f"請將以下自傳或申請動機改寫成「{tone}」語氣，並給出 3 條修改建議。不要捏造原文沒有的經歷。\n"
        "回覆格式必須嚴格遵守：\n"
        "1. 先寫「改寫：」再接改寫後的全文（可分段）。\n"
        "2. 全文結束後，每一行以「建議：」開頭寫一條建議。\n\n"
        f"原文：\n{text}"
    )


def call_groq(text: str, tone: str) -> str:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("Missing GROQ_API_KEY")

    client = Groq(api_key=api_key)
    resp = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": build_prompt(text, tone)}],
    )
    return resp.choices[0].message.content or ""


def fake_llm(text: str, tone: str) -> str:
    return (
        f"改寫：這是以「{tone}」語氣整理後的版本。\n"
        f"{text.strip()}\n"
        "建議：補充具體成果數據。\n"
        "建議：精簡重複的轉折句。\n"
        "建議：強化與申請目標的連結。"
    )
