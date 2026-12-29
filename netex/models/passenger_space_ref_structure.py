from __future__ import annotations

from dataclasses import dataclass, field

from .deck_space_ref_structure import DeckSpaceRefStructure
from .name_of_class_passenger_space_ref_structure_type import (
    NameOfClassPassengerSpaceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerSpaceRefStructure(DeckSpaceRefStructure):
    """
    Type for a reference to a PASSENGER SPACE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PassengerSpaceRefStructure
    """

    name_of_ref_class: NameOfClassPassengerSpaceRefStructureType = field(
        default=NameOfClassPassengerSpaceRefStructureType.PASSENGER_SPACE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
