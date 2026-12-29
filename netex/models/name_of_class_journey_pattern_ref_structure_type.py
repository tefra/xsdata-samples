from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassJourneyPatternRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    JourneyPattern.
    """

    DEAD_RUN_JOURNEY_PATTERN = "DeadRunJourneyPattern"
    JOURNEY_PATTERN = "JourneyPattern"
    SERVICE_JOURNEY_PATTERN = "ServiceJourneyPattern"
    SERVICE_PATTERN = "ServicePattern"
