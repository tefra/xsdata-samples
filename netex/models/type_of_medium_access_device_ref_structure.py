from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_medium_access_device_ref_structure_type import (
    NameOfClassTypeOfMediumAccessDeviceRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfMediumAccessDeviceRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF MEDIUM ACCESS DEVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfMediumAccessDeviceRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfMediumAccessDeviceRefStructureType = field(
        default=NameOfClassTypeOfMediumAccessDeviceRefStructureType.TYPE_OF_MEDIUM_ACCESS_DEVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
