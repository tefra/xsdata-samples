from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassSingleJourneyPathRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    SingleJourneyPath.
    """

    SINGLE_JOURNEY_PATH = "SingleJourneyPath"
