from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTypeOfJourneyPatternRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TypeOfJourneyPattern.
    """

    TYPE_OF_ENTITY = "TypeOfEntity"
    TYPE_OF_JOURNEY_PATTERN = "TypeOfJourneyPattern"
