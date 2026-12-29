from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .travel_document_security_listing_ref import (
    TravelDocumentSecurityListingRef,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TravelDocumentSecurityListingRefsRelStructure(
    OneToManyRelationshipStructure
):
    """
    Type for a list of TRAVEL DOCUMENT SECURITY LISTING.s.
    """

    class Meta:
        name = "TravelDocumentSecurityListingRefs_RelStructure"

    travel_document_security_listing_ref: Sequence[
        TravelDocumentSecurityListingRef
    ] = field(
        default_factory=list,
        metadata={
            "name": "TravelDocumentSecurityListingRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
