from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_service_part_ref_structure_type import (
    NameOfClassVehicleServicePartRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleServicePartRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a VEHICLE SERVICE PART.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleServicePartRefStructure
    """

    name_of_ref_class: NameOfClassVehicleServicePartRefStructureType = field(
        default=NameOfClassVehicleServicePartRefStructureType.VEHICLE_SERVICE_PART,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
