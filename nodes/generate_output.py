from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from google import genai
from google.genai import types

MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.0-flash")

_PROMPTS_DIR = Path(__file__).parent.parent / "prompts"
_CONSTRUCTIVE_PROMPT = (_PROMPTS_DIR / "constructive_summary.md").read_text(encoding="utf-8")
_ROAST_PROMPT = (_PROMPTS_DIR / "roast.md").read_text(encoding="utf-8")


def generate_output(state: dict[str, Any]) -> dict[str, Any]:
    system_prompt = _ROAST_PROMPT if state.get("roast_mode") else _CONSTRUCTIVE_PROMPT

    data = {
        "section_scores": state["section_scores"],
        "rewritten_bullets": state["rewritten_bullets"],
    }
    user_content = (
        "Generate the feedback report from this analysis data:\n\n"
        f"```json\n{json.dumps(data, indent=2)}\n```"
    )

    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    response = client.models.generate_content(
        model=MODEL,
        contents=user_content,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
        ),
    )
    return {"final_output": response.text}
