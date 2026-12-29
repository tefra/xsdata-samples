from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_type_stop_assignment_ref_structure_type import (
    NameOfClassVehicleTypeStopAssignmentRefStructureType,
)
from .stop_assignment_ref_structure import StopAssignmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleTypeStopAssignmentRefStructure(StopAssignmentRefStructure):
    """
    Type for a reference to a VEHICLE TYPE STOP ASSIGNMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleTypeStopAssignmentRefStructure
    """

    name_of_ref_class: NameOfClassVehicleTypeStopAssignmentRefStructureType = field(
        default=NameOfClassVehicleTypeStopAssignmentRefStructureType.VEHICLE_TYPE_STOP_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
