from __future__ import annotations

from dataclasses import dataclass, field

from .customer_purchase_package_ref import CustomerPurchasePackageRef
from .entity_in_version_structure import DataManagedObjectStructure
from .marked_as_enumeration import MarkedAsEnumeration
from .multilingual_string import MultilingualString
from .private_code import PrivateCode
from .type_of_travel_document_ref import TypeOfTravelDocumentRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TravelDocumentVersionStructure(DataManagedObjectStructure):
    """
    Type for TRAVEL DOCUMENT.

    Attributes:
        name: Name of TRAVEL DOCUMENT.
        description: Description of TRAVEL DOCUMENT.
        private_code: DEPRECATED - use privateCodes. -v2.0
        type_of_travel_document_ref:
        customer_purchase_package_ref:
        marked_as: Usage status of the TRAVEL DOCUMENT+v1.1
    """

    class Meta:
        name = "TravelDocument_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_travel_document_ref: TypeOfTravelDocumentRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfTravelDocumentRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    customer_purchase_package_ref: CustomerPurchasePackageRef | None = field(
        default=None,
        metadata={
            "name": "CustomerPurchasePackageRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    marked_as: MarkedAsEnumeration | None = field(
        default=None,
        metadata={
            "name": "MarkedAs",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
