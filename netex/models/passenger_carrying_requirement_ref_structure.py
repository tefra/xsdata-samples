from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_passenger_carrying_requirement_ref_structure_type import (
    NameOfClassPassengerCarryingRequirementRefStructureType,
)
from .vehicle_requirement_ref_structure import VehicleRequirementRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerCarryingRequirementRefStructure(VehicleRequirementRefStructure):
    """
    Type for a reference to a PASSENGER CARRYING REQUIREMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PassengerCarryingRequirementRefStructure
    """

    name_of_ref_class: NameOfClassPassengerCarryingRequirementRefStructureType = field(
        default=NameOfClassPassengerCarryingRequirementRefStructureType.PASSENGER_CARRYING_REQUIREMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
