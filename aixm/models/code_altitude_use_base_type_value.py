from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeAltitudeUseBaseTypeValue(StrEnum):
    ABOVE_LOWER = "ABOVE_LOWER"
    BELOW_UPPER = "BELOW_UPPER"
    AT_LOWER = "AT_LOWER"
    BETWEEN = "BETWEEN"
    RECOMMENDED = "RECOMMENDED"
    EXPECT_LOWER = "EXPECT_LOWER"
    AS_ASSIGNED = "AS_ASSIGNED"
