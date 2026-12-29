from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_simple_vehicle_type_ref_structure_type import (
    NameOfClassSimpleVehicleTypeRefStructureType,
)
from .transport_type_ref_structure import TransportTypeRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SimpleVehicleTypeRefStructure(TransportTypeRefStructure):
    """
    Type for a reference to a PERSONAL TRANSPORT TYPE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SimpleVehicleTypeRefStructure
    """

    name_of_ref_class: NameOfClassSimpleVehicleTypeRefStructureType = field(
        default=NameOfClassSimpleVehicleTypeRefStructureType.SIMPLE_VEHICLE_TYPE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
