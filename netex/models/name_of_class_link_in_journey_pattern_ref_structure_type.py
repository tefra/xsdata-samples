from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassLinkInJourneyPatternRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    LinkInJourneyPattern.
    """

    LINK_IN_JOURNEY_PATTERN = "LinkInJourneyPattern"
    TIMING_LINK_IN_JOURNEY_PATTERN = "TimingLinkInJourneyPattern"
