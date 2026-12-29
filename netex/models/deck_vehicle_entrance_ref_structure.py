from __future__ import annotations

from dataclasses import dataclass, field

from .deck_entrance_ref_structure import DeckEntranceRefStructure
from .name_of_class_deck_vehicle_entrance_ref_structure_type import (
    NameOfClassDeckVehicleEntranceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckVehicleEntranceRefStructure(DeckEntranceRefStructure):
    """
    Type for a reference to a DECK VEHICLE ENTRANCE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DeckVehicleEntranceRefStructure
    """

    name_of_ref_class: NameOfClassDeckVehicleEntranceRefStructureType = field(
        default=NameOfClassDeckVehicleEntranceRefStructureType.DECK_VEHICLE_ENTRANCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
