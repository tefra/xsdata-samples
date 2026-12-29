from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_retail_device_security_listing_ref_structure_type import (
    NameOfClassRetailDeviceSecurityListingRefStructureType,
)
from .security_listing_ref_structure import SecurityListingRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RetailDeviceSecurityListingRefStructure(SecurityListingRefStructure):
    """
    Type for Reference to a RETAIL DEVICE SECURITY LISTING..

    Attributes:
        name_of_ref_class: Automatic reference class for
            RetailDeviceSecurityListingRefStructure
    """

    name_of_ref_class: NameOfClassRetailDeviceSecurityListingRefStructureType = field(
        default=NameOfClassRetailDeviceSecurityListingRefStructureType.RETAIL_DEVICE_SECURITY_LISTING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
