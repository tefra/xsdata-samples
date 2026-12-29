from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_retail_device_ref_structure_type import (
    NameOfClassTypeOfRetailDeviceRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfRetailDeviceRefStructure(TypeOfValueRefStructure):
    """
    Type for Reference to a TYPE OF RETAIL DEVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfRetailDeviceRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfRetailDeviceRefStructureType = field(
        default=NameOfClassTypeOfRetailDeviceRefStructureType.TYPE_OF_RETAIL_DEVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
