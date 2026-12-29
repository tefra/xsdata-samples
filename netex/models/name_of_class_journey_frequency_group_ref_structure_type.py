from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassJourneyFrequencyGroupRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    JourneyFrequencyGroup.
    """

    HEADWAY_JOURNEY_GROUP = "HeadwayJourneyGroup"
    RHYTHMICAL_JOURNEY_GROUP = "RhythmicalJourneyGroup"
