from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


class SimpleFilterTypeComparator(StrEnum):
    LE = "LE"
    LT = "LT"
    GE = "GE"
    GT = "GT"
    EQ = "EQ"
    NE = "NE"
    LIKE = "Like"
    NOT_LIKE = "NotLike"
