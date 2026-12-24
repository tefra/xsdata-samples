from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class UomDepthTypeValue(StrEnum):
    MM = "MM"
    CM = "CM"
    IN = "IN"
    FT = "FT"
