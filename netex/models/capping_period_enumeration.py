from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class CappingPeriodEnumeration(StrEnum):
    """
    Allowed values for CAPPING PERIOD.
    """

    DAY = "day"
    WEEK = "week"
    MONTH = "month"
    NONE = "none"
