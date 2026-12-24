from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_ref_structure_type import (
    NameOfClassVehicleRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassVehicleRefStructureType = field(
        default=NameOfClassVehicleRefStructureType.VEHICLE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
