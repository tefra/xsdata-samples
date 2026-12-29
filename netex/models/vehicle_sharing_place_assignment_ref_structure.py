from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_sharing_place_assignment_ref_structure_type import (
    NameOfClassVehicleSharingPlaceAssignmentRefStructureType,
)
from .vehicle_service_place_assignment_ref_structure import (
    VehicleServicePlaceAssignmentRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleSharingPlaceAssignmentRefStructure(
    VehicleServicePlaceAssignmentRefStructure
):
    """
    Type for a reference to a VEHICLE SHARING PLACE ASSIGNMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleSharingPlaceAssignmentRefStructure
    """

    name_of_ref_class: NameOfClassVehicleSharingPlaceAssignmentRefStructureType = field(
        default=NameOfClassVehicleSharingPlaceAssignmentRefStructureType.VEHICLE_SHARING_PLACE_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
