from __future__ import annotations

from dataclasses import dataclass, field

from .customer_security_listing_versioned_child_structure import (
    CustomerSecurityListingVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerSecurityListing(CustomerSecurityListingVersionedChildStructure):
    """
    A listing of a CUSTOMER on a SECURITY LIST.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
