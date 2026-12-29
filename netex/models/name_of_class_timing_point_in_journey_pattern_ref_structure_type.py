from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTimingPointInJourneyPatternRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TimingPointInJourneyPattern.
    """

    TIMING_POINT_IN_JOURNEY_PATTERN = "TimingPointInJourneyPattern"
