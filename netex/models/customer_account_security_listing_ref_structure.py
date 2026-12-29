from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_customer_account_security_listing_ref_structure_type import (
    NameOfClassCustomerAccountSecurityListingRefStructureType,
)
from .security_listing_ref_structure import SecurityListingRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerAccountSecurityListingRefStructure(SecurityListingRefStructure):
    """
    Type for Reference to a CUSTOMER ACCOUNT SECURITY LISTING..

    Attributes:
        name_of_ref_class: Automatic reference class for
            CustomerAccountSecurityListingRefStructure
    """

    name_of_ref_class: NameOfClassCustomerAccountSecurityListingRefStructureType = field(
        default=NameOfClassCustomerAccountSecurityListingRefStructureType.CUSTOMER_ACCOUNT_SECURITY_LISTING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
