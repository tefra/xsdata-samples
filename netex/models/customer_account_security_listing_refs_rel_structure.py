from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .customer_account_security_listing_ref import (
    CustomerAccountSecurityListingRef,
)
from .one_to_many_relationship_structure import OneToManyRelationshipStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerAccountSecurityListingRefsRelStructure(
    OneToManyRelationshipStructure
):
    """
    Type for a list of CUSTOMER ACCOUNT SECURITY LISTING.s.
    """

    class Meta:
        name = "customerAccountSecurityListingRefs_RelStructure"

    customer_account_security_listing_ref: Sequence[
        CustomerAccountSecurityListingRef
    ] = field(
        default_factory=list,
        metadata={
            "name": "CustomerAccountSecurityListingRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
