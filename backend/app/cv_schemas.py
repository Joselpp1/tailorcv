"""Schemas for TailorCV.

CVData      -> the original resume, extracted word for word from the PDF text.
TailoredCV  -> what the AI proposes for one job posting. It never contains facts
               (dates, companies, degrees): it only points to CVData items by index,
               and every rewritten text carries the original phrases it comes from.
"""

from typing import Literal

from pydantic import BaseModel, Field

# ---------- Original resume (extraction step) ----------


class Experience(BaseModel):
    role: str = Field(min_length=1)
    organization: str | None = None
    location: str | None = None
    start: str | None = None  # literal text, e.g. "Ago 2025". Never parsed.
    end: str | None = None  # literal text, e.g. "Feb 2026" or "Presente"
    bullets: list[str] = Field(default_factory=list)  # copied word for word


class Project(BaseModel):
    name: str = Field(min_length=1)
    context: str | None = None  # e.g. "Proyecto personal, en desarrollo activo"
    dates: str | None = None
    description: str = ""


class Education(BaseModel):
    degree: str = Field(min_length=1)
    institution: str | None = None
    location: str | None = None
    start: str | None = None
    end: str | None = None
    details: str | None = None


class Certification(BaseModel):
    name: str = Field(min_length=1)
    issuer: str | None = None
    date: str | None = None
    details: str | None = None


class SkillGroup(BaseModel):
    category: str = Field(min_length=1)
    items: list[str] = Field(default_factory=list)


class LanguageSkill(BaseModel):
    language: str = Field(min_length=1)
    level: str | None = None


class CVData(BaseModel):
    language: Literal["es", "en"]  # language the resume is written in
    full_name: str = Field(min_length=1)
    headline: str | None = None
    location: str | None = None
    contact: list[str] = Field(default_factory=list)  # email, phone, links as written
    summary: str | None = None
    experience: list[Experience] = Field(default_factory=list)
    projects: list[Project] = Field(default_factory=list)
    education: list[Education] = Field(default_factory=list)
    certifications: list[Certification] = Field(default_factory=list)
    skills: list[SkillGroup] = Field(default_factory=list)
    languages: list[LanguageSkill] = Field(default_factory=list)
    soft_skills: list[str] = Field(default_factory=list)


# ---------- Tailored proposal (adaptation step) ----------


class TracedText(BaseModel):
    """A rewritten text plus the exact phrases of the original resume that support it."""

    text: str = Field(min_length=1)
    sources: list[str] = Field(min_length=1)


class TailoredEntry(BaseModel):
    """An experience or project of the original resume, with rewritten bullets.

    `ref` is the index of the item in CVData.experience or CVData.projects.
    Role, organization and dates are copied from CVData by code, never by the AI.
    """

    ref: int = Field(ge=0)
    bullets: list[TracedText] = Field(default_factory=list)


class TailoredSkillGroup(BaseModel):
    category: str = Field(min_length=1)  # a label, may be renamed or regrouped
    items: list[TracedText] = Field(default_factory=list)


class Match(BaseModel):
    """A posting requirement the candidate meets, with the evidence."""

    requirement: str = Field(min_length=1)
    posting_source: str = Field(min_length=1)  # exact phrase from the posting
    cv_sources: list[str] = Field(min_length=1)  # exact phrases from the resume


class Gap(BaseModel):
    """A posting requirement the resume gives no evidence for. Never hidden."""

    requirement: str = Field(min_length=1)
    posting_source: str = Field(min_length=1)
    kind: Literal["required", "nice_to_have"]
    suggestion: str | None = None  # honest advice, e.g. a small project to learn it


class Confirmation(BaseModel):
    """Something the posting values that the resume does not state.

    It is NOT added to the resume: the user decides if it is true.
    """

    claim: str = Field(min_length=1)  # e.g. "Pensamiento lógico"
    posting_source: str = Field(min_length=1)


SectionName = Literal["experience", "projects", "skills", "education", "certifications", "languages"]


class TailoredCV(BaseModel):
    headline: TracedText | None = None
    summary: list[TracedText] = Field(default_factory=list)  # one item per sentence
    section_order: list[SectionName] = Field(default_factory=list)
    experience: list[TailoredEntry] = Field(default_factory=list)
    projects: list[TailoredEntry] = Field(default_factory=list)
    skills: list[TailoredSkillGroup] = Field(default_factory=list)
    education_refs: list[int] = Field(default_factory=list)
    certification_refs: list[int] = Field(default_factory=list)
    matches: list[Match] = Field(default_factory=list)
    gaps: list[Gap] = Field(default_factory=list)
    confirmations: list[Confirmation] = Field(default_factory=list)