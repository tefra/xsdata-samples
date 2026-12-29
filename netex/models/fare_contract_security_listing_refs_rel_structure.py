from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .fare_contract_security_listing_ref import FareContractSecurityListingRef
from .one_to_many_relationship_structure import OneToManyRelationshipStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareContractSecurityListingRefsRelStructure(
    OneToManyRelationshipStructure
):
    """
    Type for a list of FARE CONTRACT SECURITY LISTING.s.
    """

    class Meta:
        name = "FareContractSecurityListingRefs_RelStructure"

    fare_contract_security_listing_ref: Sequence[
        FareContractSecurityListingRef
    ] = field(
        default_factory=list,
        metadata={
            "name": "FareContractSecurityListingRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
