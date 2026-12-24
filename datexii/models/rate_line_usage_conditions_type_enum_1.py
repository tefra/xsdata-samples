from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


class RateLineUsageConditionsTypeEnum1(StrEnum):
    FIXED_DURATION = "fixedDuration"
    FIXED_NUMBER = "fixedNumber"
    ONCE = "once"
    UNLIMITED = "unlimited"
    EXTENDED = "_extended"
