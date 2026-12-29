from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassObservedPassingTimeRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    ObservedPassingTime.
    """

    DATED_PASSING_TIME = "DatedPassingTime"
    OBSERVED_PASSING_TIME = "ObservedPassingTime"
