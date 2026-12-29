from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_passenger_capacity_ref_structure_type import (
    NameOfClassPassengerCapacityRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerCapacityRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a PASSENGER CAPACITY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PassengerCapacityRefStructure
    """

    name_of_ref_class: NameOfClassPassengerCapacityRefStructureType = field(
        default=NameOfClassPassengerCapacityRefStructureType.PASSENGER_CAPACITY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
