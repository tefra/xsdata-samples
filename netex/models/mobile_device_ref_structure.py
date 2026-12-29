from __future__ import annotations

from dataclasses import dataclass, field

from .medium_access_device_ref_structure import MediumAccessDeviceRefStructure
from .name_of_class_mobile_device_ref_structure_type import (
    NameOfClassMobileDeviceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MobileDeviceRefStructure(MediumAccessDeviceRefStructure):
    """
    Type for a reference to a MOBILE DEVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            MobileDeviceRefStructure
    """

    name_of_ref_class: NameOfClassMobileDeviceRefStructureType = field(
        default=NameOfClassMobileDeviceRefStructureType.MOBILE_DEVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
