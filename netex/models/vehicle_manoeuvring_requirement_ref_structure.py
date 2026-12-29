from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_manoeuvring_requirement_ref_structure_type import (
    NameOfClassVehicleManoeuvringRequirementRefStructureType,
)
from .vehicle_requirement_ref_structure import VehicleRequirementRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleManoeuvringRequirementRefStructure(
    VehicleRequirementRefStructure
):
    """
    Type for a reference to a VEHICLE REQUIREMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleManoeuvringRequirementRefStructure
    """

    name_of_ref_class: NameOfClassVehicleManoeuvringRequirementRefStructureType = field(
        default=NameOfClassVehicleManoeuvringRequirementRefStructureType.VEHICLE_MANOEUVRING_REQUIREMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
