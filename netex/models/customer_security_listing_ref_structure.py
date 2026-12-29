from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_customer_security_listing_ref_structure_type import (
    NameOfClassCustomerSecurityListingRefStructureType,
)
from .security_listing_ref_structure import SecurityListingRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerSecurityListingRefStructure(SecurityListingRefStructure):
    """
    Type for Reference to a CUSTOMER SECURITY LISTING..

    Attributes:
        name_of_ref_class: Automatic reference class for
            CustomerSecurityListingRefStructure
    """

    name_of_ref_class: NameOfClassCustomerSecurityListingRefStructureType = field(
        default=NameOfClassCustomerSecurityListingRefStructureType.CUSTOMER_SECURITY_LISTING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
