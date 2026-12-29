from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_model_ref_structure_type import (
    NameOfClassVehicleModelRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleModelRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a VEHICLE MODEL.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleModelRefStructure
    """

    name_of_ref_class: NameOfClassVehicleModelRefStructureType = field(
        default=NameOfClassVehicleModelRefStructureType.VEHICLE_MODEL,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
