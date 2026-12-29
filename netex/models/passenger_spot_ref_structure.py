from __future__ import annotations

from dataclasses import dataclass, field

from .locatable_spot_ref_structure import LocatableSpotRefStructure
from .name_of_class_passenger_spot_ref_structure_type import (
    NameOfClassPassengerSpotRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerSpotRefStructure(LocatableSpotRefStructure):
    """
    Type for a reference to a PASSENGER SPOT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PassengerSpotRefStructure
    """

    name_of_ref_class: NameOfClassPassengerSpotRefStructureType = field(
        default=NameOfClassPassengerSpotRefStructureType.PASSENGER_SPOT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
