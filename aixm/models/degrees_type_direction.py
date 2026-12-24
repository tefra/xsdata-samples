from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


class DegreesTypeDirection(StrEnum):
    N = "N"
    E = "E"
    S = "S"
    W = "W"
    PLUS_SIGN = "+"
    HYPHEN_MINUS = "-"
