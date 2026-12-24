from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


class PostedContentType(StrEnum):
    PREPRINT = "preprint"
    BLOG = "blog"
    LETTER = "letter"
    OTHER = "other"
    POSTER = "poster"
    REVIEW = "review"
