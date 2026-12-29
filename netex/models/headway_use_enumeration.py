from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class HeadwayUseEnumeration(StrEnum):
    """
    Allowed values for headway use.

    Attributes:
        DISPLAY_PASSING_TIMES_ONLY: You have a headway service but still
            display passing times only.
        DISPLAY_AS_WELL_AS_PASSING_TIMES: You have a headway service and
            display both passing times and frequency.
        DISPLAY_INSTEAD_OF_PASSING_TIMES: You have a headway service and
            only display frequency.
    """

    DISPLAY_PASSING_TIMES_ONLY = "DisplayPassingTimesOnly"
    DISPLAY_AS_WELL_AS_PASSING_TIMES = "DisplayAsWellAsPassingTimes"
    DISPLAY_INSTEAD_OF_PASSING_TIMES = "DisplayInsteadOfPassingTimes"
