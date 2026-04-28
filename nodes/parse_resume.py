from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from google import genai
from google.genai import types

from utils.schemas import ResumeData

MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.0-flash")

_SYSTEM_PROMPT = (Path(__file__).parent.parent / "prompts" / "parse_resume.md").read_text(encoding="utf-8")


def parse_resume(state: dict[str, Any]) -> dict[str, Any]:
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    response = client.models.generate_content(
        model=MODEL,
        contents=f"Parse this resume:\n\n{state['resume_text']}",
        config=types.GenerateContentConfig(
            system_instruction=_SYSTEM_PROMPT,
            response_mime_type="application/json",
            response_schema=ResumeData,
        ),
    )
    return {"parsed_resume": json.loads(response.text)}
