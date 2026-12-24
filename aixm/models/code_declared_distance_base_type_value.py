from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeDeclaredDistanceBaseTypeValue(StrEnum):
    LDA = "LDA"
    TORA = "TORA"
    TODA = "TODA"
    ASDA = "ASDA"
    DTHR = "DTHR"
    TODAH = "TODAH"
    RTODAH = "RTODAH"
    LDAH = "LDAH"
