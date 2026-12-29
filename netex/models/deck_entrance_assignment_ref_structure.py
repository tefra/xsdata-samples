from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_passenger_boarding_position_assignment_ref_structure_type import (
    NameOfClassPassengerBoardingPositionAssignmentRefStructureType,
)
from .passenger_boarding_position_assignment_ref_structure import (
    PassengerBoardingPositionAssignmentRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckEntranceAssignmentRefStructure(
    PassengerBoardingPositionAssignmentRefStructure
):
    """
    Type for a reference to a DECK ENTRANCE ASSIGNMENT.

    Attributes:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
    """

    class Meta:
        name = "deckEntranceAssignmentRefStructure"

    name_of_ref_class: (
        NameOfClassPassengerBoardingPositionAssignmentRefStructureType | None
    ) = field(
        default=None,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
