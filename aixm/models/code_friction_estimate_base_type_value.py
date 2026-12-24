from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeFrictionEstimateBaseTypeValue(StrEnum):
    GOOD = "GOOD"
    MEDIUM_GOOD = "MEDIUM_GOOD"
    MEDIUM = "MEDIUM"
    MEDIUM_POOR = "MEDIUM_POOR"
    POOR = "POOR"
    UNRELIABLE = "UNRELIABLE"
