from __future__ import annotations

from dataclasses import dataclass, field

from .deck_entrance_ref_structure import DeckEntranceRefStructure
from .name_of_class_passenger_entrance_ref_structure_type import (
    NameOfClassPassengerEntranceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerEntranceRefStructure(DeckEntranceRefStructure):
    """
    Type for a reference to a PASSENGER ENTRANCE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PassengerEntranceRefStructure
    """

    name_of_ref_class: NameOfClassPassengerEntranceRefStructureType = field(
        default=NameOfClassPassengerEntranceRefStructureType.PASSENGER_ENTRANCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
