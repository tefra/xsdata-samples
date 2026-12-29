from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassSingleJourneyRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    SingleJourney.
    """

    SINGLE_JOURNEY = "SingleJourney"
