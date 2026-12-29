from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_ref_structure import AssignmentRefStructure
from .name_of_class_vehicle_access_credentials_assignment_ref_structure_type import (
    NameOfClassVehicleAccessCredentialsAssignmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleAccessCredentialsAssignmentRefStructure(AssignmentRefStructure):
    """
    Type for a reference to a VEHICLE ACCESS CREDENTIALS ASSIGNMENT.
    +v1.2.2.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleAccessCredentialsAssignmentRefStructure
    """

    name_of_ref_class: NameOfClassVehicleAccessCredentialsAssignmentRefStructureType = field(
        default=NameOfClassVehicleAccessCredentialsAssignmentRefStructureType.VEHICLE_ACCESS_CREDENTIALS_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
