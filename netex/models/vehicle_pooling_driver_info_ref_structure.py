from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_pooling_driver_info_ref_structure_type import (
    NameOfClassVehiclePoolingDriverInfoRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePoolingDriverInfoRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a VEHICLE POOLING DRIVER INFO.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehiclePoolingDriverInfoRefStructure
    """

    name_of_ref_class: NameOfClassVehiclePoolingDriverInfoRefStructureType = field(
        default=NameOfClassVehiclePoolingDriverInfoRefStructureType.VEHICLE_POOLING_DRIVER_INFO,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
