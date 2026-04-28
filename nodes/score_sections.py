from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from google import genai
from google.genai import types

from utils.schemas import SectionScores

MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.0-flash")

_SYSTEM_PROMPT = (Path(__file__).parent.parent / "prompts" / "score_sections.md").read_text(encoding="utf-8")


def score_sections(state: dict[str, Any]) -> dict[str, Any]:
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    user_content = (
        "Score this resume against the job description requirements.\n\n"
        f"RESUME (parsed):\n{json.dumps(state['parsed_resume'], indent=2)}\n\n"
        f"JD REQUIREMENTS (parsed):\n{json.dumps(state['jd_requirements'], indent=2)}"
    )
    response = client.models.generate_content(
        model=MODEL,
        contents=user_content,
        config=types.GenerateContentConfig(
            system_instruction=_SYSTEM_PROMPT,
            response_mime_type="application/json",
            response_schema=SectionScores,
        ),
    )
    return {"section_scores": json.loads(response.text)}
