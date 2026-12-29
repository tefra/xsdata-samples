from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_medium_access_device_security_listing_ref_structure_type import (
    NameOfClassMediumAccessDeviceSecurityListingRefStructureType,
)
from .security_listing_ref_structure import SecurityListingRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MediumAccessDeviceSecurityListingRefStructure(
    SecurityListingRefStructure
):
    """
    Type for Reference to a MEDIUM ACCESS DEVICE SECURITY LISTING.

    Attributes:
        name_of_ref_class: Automatic reference class for
            MediumAccessDeviceSecurityListingRefStructure
    """

    name_of_ref_class: NameOfClassMediumAccessDeviceSecurityListingRefStructureType = field(
        default=NameOfClassMediumAccessDeviceSecurityListingRefStructureType.MEDIUM_ACCESS_DEVICE_SECURITY_LISTING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
