from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_travel_document_security_listing_ref_structure_type import (
    NameOfClassTravelDocumentSecurityListingRefStructureType,
)
from .security_listing_ref_structure import SecurityListingRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TravelDocumentSecurityListingRefStructure(SecurityListingRefStructure):
    """
    Type for Reference to a TRAVEL DOCUMENT SECURITY LISTING..

    Attributes:
        name_of_ref_class: Automatic reference class for
            TravelDocumentSecurityListingRefStructure
    """

    name_of_ref_class: NameOfClassTravelDocumentSecurityListingRefStructureType = field(
        default=NameOfClassTravelDocumentSecurityListingRefStructureType.TRAVEL_DOCUMENT_SECURITY_LISTING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
