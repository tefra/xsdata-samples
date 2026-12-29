from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_medium_access_device_ref_structure_type import (
    NameOfClassMediumAccessDeviceRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MediumAccessDeviceRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a MEDIUM ACCESS DEVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            MediumAccessDeviceRefStructure
    """

    name_of_ref_class: NameOfClassMediumAccessDeviceRefStructureType = field(
        default=NameOfClassMediumAccessDeviceRefStructureType.MEDIUM_ACCESS_DEVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
