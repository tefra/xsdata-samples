from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class TimingPointStatusEnumeration(StrEnum):
    """
    Allowed values for TYPE OF TIMING POINT.
    """

    TIMING_POINT = "timingPoint"
    SECONDARY_TIMING_POINT = "secondaryTimingPoint"
    NOT_TIMING_POINT = "notTimingPoint"
