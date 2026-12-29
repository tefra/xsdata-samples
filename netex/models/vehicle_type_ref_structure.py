from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_type_ref_structure_type import (
    NameOfClassVehicleTypeRefStructureType,
)
from .transport_type_ref_structure import TransportTypeRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleTypeRefStructure(TransportTypeRefStructure):
    """
    Type for a reference to a VEHICLE TYPE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleTypeRefStructure
    """

    name_of_ref_class: NameOfClassVehicleTypeRefStructureType = field(
        default=NameOfClassVehicleTypeRefStructureType.VEHICLE_TYPE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
