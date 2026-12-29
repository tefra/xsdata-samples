from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_pooler_profile_ref_structure_type import (
    NameOfClassVehiclePoolerProfileRefStructureType,
)
from .user_profile_ref_structure import UserProfileRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePoolerProfileRefStructure(UserProfileRefStructure):
    """
    Type for Reference to a VEHICLE POOLER PROFILE usage parameter.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehiclePoolerProfileRefStructure
    """

    name_of_ref_class: NameOfClassVehiclePoolerProfileRefStructureType = field(
        default=NameOfClassVehiclePoolerProfileRefStructureType.VEHICLE_POOLER_PROFILE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
