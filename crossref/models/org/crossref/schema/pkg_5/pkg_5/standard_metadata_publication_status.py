from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


class StandardMetadataPublicationStatus(StrEnum):
    RELEASED = "released"
    WITHDRAWN = "withdrawn"
