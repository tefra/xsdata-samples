from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_service_ref_structure_type import (
    NameOfClassVehicleServiceRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleServiceRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a VEHICLE SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleServiceRefStructure
    """

    name_of_ref_class: NameOfClassVehicleServiceRefStructureType = field(
        default=NameOfClassVehicleServiceRefStructureType.VEHICLE_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
