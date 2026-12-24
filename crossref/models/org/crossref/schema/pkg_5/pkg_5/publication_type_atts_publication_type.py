from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


class PublicationTypeAttsPublicationType(StrEnum):
    ABSTRACT_ONLY = "abstract_only"
    FULL_TEXT = "full_text"
    BIBLIOGRAPHIC_RECORD = "bibliographic_record"
