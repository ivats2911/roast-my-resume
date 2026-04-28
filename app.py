from __future__ import annotations

import os
import random
from typing import Generator

from dotenv import load_dotenv

load_dotenv()

from graph import graph_app
from utils.pdf_parser import extract_text_from_pdf

LOADING_MESSAGES = [
    "Reading your resume... and judging silently.",
    "Counting your buzzwords...",
    "Checking if 'team player' is still on there...",
    "Comparing your skills to what they actually want...",
    "Deciding how honest to be...",
]


def run_pipeline(
    resume_text: str,
    resume_file: bytes | None,
    job_description: str,
    roast_mode: bool,
) -> Generator[str, None, None]:
    if not job_description or not job_description.strip():
        yield "Please paste a job description."
        return

    if resume_file is not None:
        try:
            text = extract_text_from_pdf(resume_file)
        except Exception as e:
            yield f"Could not parse PDF: {e}"
            return
    elif resume_text and resume_text.strip():
        text = resume_text.strip()
    else:
        yield "Please paste your resume text or upload a PDF."
        return

    yield f"*{random.choice(LOADING_MESSAGES)}*"

    try:
        state = {
            "resume_text": text,
            "job_description_raw": job_description.strip(),
            "roast_mode": roast_mode,
        }
        result = graph_app.invoke(state)
        yield result["final_output"]
    except Exception as e:
        yield f"Something went wrong: {e}\n\nCheck that your `ANTHROPIC_API_KEY` is set."


def build_ui():
    import gradio as gr

    with gr.Blocks(
        title="Roast My Resume",
        theme=gr.themes.Soft(),
        css=".gr-button-primary { background: #e84545 !important; }",
    ) as demo:
        gr.Markdown(
            "# Roast My Resume\n"
            "**Brutally honest, JD-tuned feedback. Powered by a 5-node AI agent.**"
        )

        with gr.Row():
            with gr.Column(scale=1):
                resume_text = gr.Textbox(
                    label="Paste your resume",
                    lines=18,
                    placeholder="Paste resume text here...",
                )
                resume_file = gr.File(
                    label="Or upload PDF (takes precedence)",
                    file_types=[".pdf"],
                    type="binary",
                )
            with gr.Column(scale=1):
                jd_text = gr.Textbox(
                    label="Job description",
                    lines=18,
                    placeholder="Paste the job description here...",
                )

        with gr.Row():
            roast_toggle = gr.Checkbox(
                label="Roast Mode — no punches pulled",
                value=False,
            )
            submit_btn = gr.Button("Analyze", variant="primary", scale=2)

        output = gr.Markdown(label="Feedback")

        gr.Markdown(
            "*Privacy: Nothing is stored. All processing is per-session and discarded.*"
        )

        submit_btn.click(
            fn=run_pipeline,
            inputs=[resume_text, resume_file, jd_text, roast_toggle],
            outputs=output,
        )

    return demo


if __name__ == "__main__":
    build_ui().launch()
