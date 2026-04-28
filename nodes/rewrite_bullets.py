from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from google import genai
from google.genai import types

from utils.schemas import RewrittenBullets

MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.0-flash")

_SYSTEM_PROMPT = (Path(__file__).parent.parent / "prompts" / "rewrite_bullets.md").read_text(encoding="utf-8")


def _collect_bullets(parsed_resume: dict[str, Any]) -> list[str]:
    bullets: list[str] = []
    for role in parsed_resume.get("experience", []):
        bullets.extend(role.get("bullets", []))
    return bullets


def rewrite_bullets(state: dict[str, Any]) -> dict[str, Any]:
    all_bullets = _collect_bullets(state["parsed_resume"])
    if not all_bullets:
        return {"rewritten_bullets": {"rewrites": []}}

    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    user_content = (
        "Identify and rewrite the 3 weakest bullets from this resume relative to the JD.\n\n"
        f"ALL RESUME BULLETS:\n{json.dumps(all_bullets, indent=2)}\n\n"
        f"JD REQUIREMENTS:\n{json.dumps(state['jd_requirements'], indent=2)}\n\n"
        f"SECTION SCORES (context on which roles scored lowest):\n"
        f"{json.dumps(state['section_scores'].get('experience_scores', []), indent=2)}"
    )
    response = client.models.generate_content(
        model=MODEL,
        contents=user_content,
        config=types.GenerateContentConfig(
            system_instruction=_SYSTEM_PROMPT,
            response_mime_type="application/json",
            response_schema=RewrittenBullets,
        ),
    )
    return {"rewritten_bullets": json.loads(response.text)}
