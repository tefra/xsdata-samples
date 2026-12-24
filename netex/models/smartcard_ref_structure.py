from __future__ import annotations

from dataclasses import dataclass, field

from .medium_access_device_ref_structure import MediumAccessDeviceRefStructure
from .name_of_class_smartcard_ref_structure_type import (
    NameOfClassSmartcardRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SmartcardRefStructure(MediumAccessDeviceRefStructure):
    name_of_ref_class: NameOfClassSmartcardRefStructureType = field(
        default=NameOfClassSmartcardRefStructureType.SMARTCARD,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
