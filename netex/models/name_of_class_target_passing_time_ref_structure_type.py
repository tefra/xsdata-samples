from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTargetPassingTimeRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TargetPassingTime.
    """

    DATED_PASSING_TIME = "DatedPassingTime"
    TARGET_PASSING_TIME = "TargetPassingTime"
