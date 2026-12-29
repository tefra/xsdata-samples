from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTimeDemandProfileRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TimeDemandProfile.
    """

    TIME_DEMAND_PROFILE = "TimeDemandProfile"
