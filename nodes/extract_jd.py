from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from google import genai
from google.genai import types

from utils.schemas import JDRequirements

MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.0-flash")

_SYSTEM_PROMPT = (Path(__file__).parent.parent / "prompts" / "extract_jd.md").read_text(encoding="utf-8")


def extract_jd(state: dict[str, Any]) -> dict[str, Any]:
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    response = client.models.generate_content(
        model=MODEL,
        contents=f"Extract requirements from this job description:\n\n{state['job_description_raw']}",
        config=types.GenerateContentConfig(
            system_instruction=_SYSTEM_PROMPT,
            response_mime_type="application/json",
            response_schema=JDRequirements,
        ),
    )
    return {"jd_requirements": json.loads(response.text)}
