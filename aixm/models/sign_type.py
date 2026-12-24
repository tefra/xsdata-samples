from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


class SignType(StrEnum):
    """
    gml:SignType is a convenience type with values "+" (plus) and "-"
    (minus).
    """

    HYPHEN_MINUS = "-"
    PLUS_SIGN = "+"
