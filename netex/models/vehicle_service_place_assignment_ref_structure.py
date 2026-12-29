from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_ref_structure import AssignmentRefStructure
from .name_of_class_vehicle_service_place_assignment_ref_structure_type import (
    NameOfClassVehicleServicePlaceAssignmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleServicePlaceAssignmentRefStructure(AssignmentRefStructure):
    """
    Type for a reference to a VEHICLE SERVICE PLACE ASSIGNMENT. +v1.2.2.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleServicePlaceAssignmentRefStructure
    """

    name_of_ref_class: NameOfClassVehicleServicePlaceAssignmentRefStructureType = field(
        default=NameOfClassVehicleServicePlaceAssignmentRefStructureType.VEHICLE_SERVICE_PLACE_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
