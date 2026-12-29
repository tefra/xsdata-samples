from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_parking_properties_ref_structure_type import (
    NameOfClassParkingPropertiesRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingPropertiesRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a PARKING PROPERTIES.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ParkingPropertiesRefStructure
    """

    name_of_ref_class: NameOfClassParkingPropertiesRefStructureType = field(
        default=NameOfClassParkingPropertiesRefStructureType.PARKING_PROPERTIES,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
