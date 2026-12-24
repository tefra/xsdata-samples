from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


class StdAltAsPublishedReason(StrEnum):
    EDITORIAL = "editorial"
    REVISION = "revision"
    REAPPROVAL = "reapproval"
    CORRECTION = "correction"
    AMENDMENT = "amendment"
