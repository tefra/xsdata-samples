from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_pooling_place_assignment_ref_structure_type import (
    NameOfClassVehiclePoolingPlaceAssignmentRefStructureType,
)
from .vehicle_service_place_assignment_ref_structure import (
    VehicleServicePlaceAssignmentRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePoolingPlaceAssignmentRefStructure(
    VehicleServicePlaceAssignmentRefStructure
):
    name_of_ref_class: NameOfClassVehiclePoolingPlaceAssignmentRefStructureType = field(
        default=NameOfClassVehiclePoolingPlaceAssignmentRefStructureType.VEHICLE_POOLING_PLACE_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
