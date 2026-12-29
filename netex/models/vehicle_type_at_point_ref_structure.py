from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_type_at_point_ref_structure_type import (
    NameOfClassVehicleTypeAtPointRefStructureType,
)
from .network_restriction_ref_structure import NetworkRestrictionRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleTypeAtPointRefStructure(NetworkRestrictionRefStructure):
    """
    Type for Reference to a VEHICLE TYPE AT POINT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleTypeAtPointRefStructure
    """

    name_of_ref_class: NameOfClassVehicleTypeAtPointRefStructureType = field(
        default=NameOfClassVehicleTypeAtPointRefStructureType.VEHICLE_TYPE_AT_POINT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
