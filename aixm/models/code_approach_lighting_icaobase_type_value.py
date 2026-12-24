from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeApproachLightingIcaobaseTypeValue(StrEnum):
    SIMPLE = "SIMPLE"
    CAT1 = "CAT1"
    CAT23 = "CAT23"
    CIRCLING = "CIRCLING"
    LEADIN = "LEADIN"
    NONE = "NONE"
