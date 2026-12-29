from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassEstimatedPassingTimeRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    EstimatedPassingTime.
    """

    DATED_PASSING_TIME = "DatedPassingTime"
    ESTIMATED_PASSING_TIME = "EstimatedPassingTime"
