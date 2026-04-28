from __future__ import annotations

from typing import Any, Optional
from pydantic import BaseModel, Field
from typing import TypedDict


class ExperienceRole(BaseModel):
    role: str = ""
    company: str = ""
    dates: str = ""
    bullets: list[str] = Field(default_factory=list)


class ResumeData(BaseModel):
    summary: str = ""
    experience: list[ExperienceRole] = Field(default_factory=list)
    skills: list[str] = Field(default_factory=list)
    projects: list[str] = Field(default_factory=list)
    education: str = ""


class JDRequirements(BaseModel):
    hard_skills: list[str] = Field(default_factory=list)
    soft_skills: list[str] = Field(default_factory=list)
    experience_years: int = 0
    must_haves: list[str] = Field(default_factory=list)
    nice_to_haves: list[str] = Field(default_factory=list)
    role_title: str = ""


class SectionScore(BaseModel):
    score: int
    comment: str


class ExperienceRoleScore(BaseModel):
    role: str
    company: str
    score: int
    comment: str


class MissingKeywords(BaseModel):
    critical: list[str] = Field(default_factory=list)
    helpful: list[str] = Field(default_factory=list)
    skip: list[str] = Field(default_factory=list)


class SectionScores(BaseModel):
    overall_score: int
    overall_justification: str
    verdict: str
    summary_score: SectionScore
    experience_scores: list[ExperienceRoleScore] = Field(default_factory=list)
    skills_score: SectionScore
    projects_score: Optional[SectionScore] = None
    education_issue: str = ""
    missing_keywords: MissingKeywords = Field(default_factory=MissingKeywords)


class BulletRewrite(BaseModel):
    original: str
    rewritten: str


class RewrittenBullets(BaseModel):
    rewrites: list[BulletRewrite] = Field(default_factory=list)


class ResumeState(TypedDict, total=False):
    resume_text: str
    job_description_raw: str
    roast_mode: bool
    parsed_resume: dict[str, Any]
    jd_requirements: dict[str, Any]
    section_scores: dict[str, Any]
    rewritten_bullets: dict[str, Any]
    final_output: str
