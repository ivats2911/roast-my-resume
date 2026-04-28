from __future__ import annotations

from langgraph.graph import StateGraph, END

from nodes.parse_resume import parse_resume
from nodes.extract_jd import extract_jd
from nodes.score_sections import score_sections
from nodes.rewrite_bullets import rewrite_bullets
from nodes.generate_output import generate_output
from utils.schemas import ResumeState


def build_graph() -> object:
    builder = StateGraph(ResumeState)

    builder.add_node("parse_resume", parse_resume)
    builder.add_node("extract_jd", extract_jd)
    builder.add_node("score_sections", score_sections)
    builder.add_node("rewrite_bullets", rewrite_bullets)
    builder.add_node("generate_output", generate_output)

    builder.set_entry_point("parse_resume")
    builder.add_edge("parse_resume", "extract_jd")
    builder.add_edge("extract_jd", "score_sections")
    builder.add_edge("score_sections", "rewrite_bullets")
    builder.add_edge("rewrite_bullets", "generate_output")
    builder.add_edge("generate_output", END)

    return builder.compile()


graph_app = build_graph()
