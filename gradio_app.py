import gradio as gr
from prompt import BULLETS_PROMPT, COVER_LETTER_PROMPT
from ollama_client import generate

def draft(resume, jd, do_letter, temp, max_tokens):
    if not resume.strip() or not jd.strip():
        return "Please paste both resume and job description.", ""
    bullets = generate(BULLETS_PROMPT.format(jd=jd, resume=resume), temperature=temp, max_tokens=max_tokens)
    letter = ""
    if do_letter:
        letter = generate(COVER_LETTER_PROMPT.format(jd=jd, resume=resume), temperature=temp, max_tokens=max_tokens)
    return bullets, letter

with gr.Blocks(title="CareerCopilot-Lite") as demo:
    gr.Markdown("# CareerCopilot-Lite (Ollama)\nPaste your resume and a job description. Get ATS bullets and a short cover letter.")
    with gr.Row():
        resume = gr.Textbox(label="Resume text", lines=12)
        jd = gr.Textbox(label="Job description", lines=12)
    with gr.Row():
        do_letter = gr.Checkbox(label="Also generate short cover letter", value=True)
    with gr.Row():
        temp = gr.Slider(0.0, 1.0, value=0.25, step=0.05, label="Temperature")
        max_tokens = gr.Slider(64, 1024, value=300, step=1, label="Max tokens")
    go = gr.Button("Generate")
    bullets_out = gr.Textbox(label="ATS Bullets")
    letter_out = gr.Textbox(label="Short Cover Letter")
    go.click(draft, inputs=[resume, jd, do_letter, temp, max_tokens], outputs=[bullets_out, letter_out])

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
