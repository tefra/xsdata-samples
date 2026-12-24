from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


class AnonymousSequence(StrEnum):
    FIRST = "first"
    ADDITIONAL = "additional"
