from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassMobilityJourneyFrameRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    MobilityJourneyFrame.
    """

    MOBILITY_JOURNEY_FRAME = "MobilityJourneyFrame"
