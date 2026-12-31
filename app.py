import gradio as gr
from config import TONES
from llm_client import call_groq
from service import process_autobiography


def on_submit(text, tone):
    return process_autobiography(text, tone, call_groq)


with gr.Blocks(title="AI 自傳修飾小幫手") as demo:
    gr.Markdown("# AI 自傳修飾小幫手")
    gr.Markdown("使用說明：貼上 50–800 字的自傳，選擇語氣後按「開始改寫」。")
    text_input = gr.Textbox(label="原文輸入框", lines=8)
    tone_dropdown = gr.Dropdown(choices=TONES, label="語氣", value="正式")
    submit_btn = gr.Button("開始改寫")
    status_box = gr.Textbox(label="狀態訊息", interactive=False)
    rewrite_output = gr.Textbox(label="改寫結果區", lines=8, interactive=False)
    suggestions_output = gr.Textbox(label="建議區", lines=5, interactive=False)

    submit_btn.click(
        fn=on_submit,
        inputs=[text_input, tone_dropdown],
        outputs=[status_box, rewrite_output, suggestions_output],
    )

if __name__ == "__main__":
    demo.launch()
