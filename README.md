# Roast My Resume

> Brutally honest, job-description-tuned resume feedback — powered by a multi-step AI agent.

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)
[![LangGraph](https://img.shields.io/badge/LangGraph-0.2-1C3A5E?style=flat)](https://langchain-ai.github.io/langgraph/)
[![Gemini](https://img.shields.io/badge/Gemini-2.0_Flash-4285F4?style=flat&logo=google&logoColor=white)](https://ai.google.dev)
[![Gradio](https://img.shields.io/badge/Gradio-4.x-F97316?style=flat)](https://gradio.app)
[![License: MIT](https://img.shields.io/badge/License-MIT-22C55E?style=flat)](LICENSE)

---

## What it does

Paste your resume and a job description. The agent tells you **exactly** why you're not getting callbacks — and rewrites your weakest bullets on the spot.

| Feature | Description |
|---|---|
| **Fit Score** | 0–100 score with justification, colour-coded per section |
| **The Verdict** | One-paragraph first-screen assessment, brutally specific |
| **Section Breakdown** | Per-section scores for Summary, Experience, Skills, Projects |
| **Bullet Rewrites** | 3 weakest bullets rewritten to match JD vocabulary |
| **Missing Keywords** | Critical / Helpful / Skip — categorised ATS gap analysis |
| **Roast Mode** | Same analysis, zero diplomatic filter |

---

## Architecture

Built as a **5-node LangGraph StateGraph** — not a single prompt wrapper.

```
[parse_resume] → [extract_jd] → [score_sections]
                                        ↓
              [generate_output] ← [rewrite_bullets]
```

Each node is an isolated LLM call with a structured output schema (Pydantic), so individual nodes can be swapped, tested, or upgraded independently.

| Node | Input | Output |
|---|---|---|
| `parse_resume` | Raw resume text / PDF | Structured `ResumeData` JSON |
| `extract_jd` | Raw job description | Structured `JDRequirements` JSON |
| `score_sections` | Resume + JD structs | Per-section scores, verdict, keyword gaps |
| `rewrite_bullets` | Bullets + scores + JD | 3 rewritten bullets |
| `generate_output` | All above + mode flag | Final markdown report |

---

## Tech Stack

- **Agent framework** — [LangGraph](https://langchain-ai.github.io/langgraph/) `StateGraph`
- **LLM** — Google Gemini 2.0 Flash via [`google-genai`](https://pypi.org/project/google-genai/) SDK
- **Structured outputs** — Pydantic v2 models as `response_schema` (no fragile JSON parsing)
- **PDF parsing** — [PyMuPDF](https://pymupdf.readthedocs.io/) (`fitz`)
- **UI** — [Gradio](https://gradio.app) Blocks, zero JS
- **Hosting** — [Hugging Face Spaces](https://huggingface.co/spaces) (free tier)

---

## Run Locally

```bash
git clone https://github.com/YOUR_USERNAME/roast-my-resume
cd roast-my-resume
pip install -r requirements.txt

cp .env.example .env
# Add your Gemini API key to .env
# Get one free at: aistudio.google.com

python app.py
# Open http://127.0.0.1:7860
```

---

## Project Structure

```
roast-my-resume/
├── app.py                  # Gradio UI entry point
├── graph.py                # LangGraph StateGraph definition
├── nodes/
│   ├── parse_resume.py     # Node 1 — PDF/text → structured resume
│   ├── extract_jd.py       # Node 2 — JD text → structured requirements
│   ├── score_sections.py   # Node 3 — scores + gap analysis
│   ├── rewrite_bullets.py  # Node 4 — rewrites 3 weakest bullets
│   └── generate_output.py  # Node 5 — final markdown report
├── prompts/
│   ├── roast.md            # Roast Mode prompt (few-shot calibrated)
│   ├── constructive_summary.md
│   └── ...                 # One .md file per node
└── utils/
    ├── schemas.py          # Pydantic models + LangGraph state
    └── pdf_parser.py       # PyMuPDF wrapper
```

---

## Privacy

Nothing is stored. Each request is processed in-session and discarded immediately.  
No analytics. No logging of resume content. No database.

---

## Roadmap

- [ ] Multi-language support
- [ ] Industry-specific roast templates
- [ ] LinkedIn profile URL mode

---

## License

MIT

---

*Built by [Sahil Sharma](https://www.linkedin.com/in/sahil-sharma)*
