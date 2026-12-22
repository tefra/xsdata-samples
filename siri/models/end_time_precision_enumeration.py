from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class EndTimePrecisionEnumeration(StrEnum):
    """
    Allowed values for EndTime Precision.
    """

    DAY = "day"
    HOUR = "hour"
    SECOND = "second"
    MILLI_SECOND = "milliSecond"
