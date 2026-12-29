from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


class RolesAttsType(StrEnum):
    AUTHOR = "author"
    EDITOR = "editor"
    CHAIR = "chair"
    REVIEWER = "reviewer"
    REVIEW_ASSISTANT = "review-assistant"
    STATS_REVIEWER = "stats-reviewer"
    REVIEWER_EXTERNAL = "reviewer-external"
    READER = "reader"
    TRANSLATOR = "translator"
    CORRESPONDING_AUTHOR = "corresponding-author"
    OTHER = "other"
    CONCEPTUALIZATION = "conceptualization"
    DATA_CURATION = "data-curation"
    FORMAL_ANALYSIS = "formal-analysis"
    FUNDING_ACQUISITION = "funding-acquisition"
    INVESTIGATION = "investigation"
    METHODOLOGY = "methodology"
    PROJECT_ADMINISTRATION = "project-administration"
    RESOURCES = "resources"
    SOFTWARE = "software"
    SUPERVISION = "supervision"
    VALIDATION = "validation"
    VISUALIZATION = "visualization"
    WRITING_ORIGINAL_DRAFT = "writing-original-draft"
    WRITING_REVIEW_EDITING = "writing-review-editing"
