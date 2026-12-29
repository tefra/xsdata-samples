from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from .customer_purchase_package_element_ref import (
    CustomerPurchasePackageElementRef,
)
from .customer_purchase_parameter_assignments_rel_structure import (
    CustomerPurchaseParameterAssignmentsRelStructure,
)
from .entity_in_version_structure import VersionedChildStructure
from .fare_structure_element_in_sequence_ref import (
    FareStructureElementInSequenceRef,
)
from .fare_structure_element_ref import FareStructureElementRef
from .marked_as_enumeration import MarkedAsEnumeration
from .validable_element_ref import ValidableElementRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerPurchasePackageElementAccessVersionedChildStructure(
    VersionedChildStructure
):
    """
    Type for a CUSTOMER PURCHASE PACKAGE ELEMENT ACCESS. +v1.1.

    Attributes:
        customer_purchase_package_element_ref:
        validable_element_ref:
        fare_structure_element_ref:
        fare_structure_element_in_sequence_ref:
        marked_as: Whether the element has been used
        access_number: Access number of instance +v1.2.2.
        start_of_validity: Start Validity of element access. +v2.0
        end_of_validity: End Validity of element access. +v2.0
        validity_parameter_assignments: PARAMETER ASSIGNMENTs applying
            to CUSTOMER PURCHASE PACKAGE ELEMENT ACCESS.
    """

    class Meta:
        name = "CustomerPurchasePackageElementAccess_VersionedChildStructure"

    customer_purchase_package_element_ref: (
        CustomerPurchasePackageElementRef | None
    ) = field(
        default=None,
        metadata={
            "name": "CustomerPurchasePackageElementRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    validable_element_ref: ValidableElementRef | None = field(
        default=None,
        metadata={
            "name": "ValidableElementRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    fare_structure_element_ref: FareStructureElementRef | None = field(
        default=None,
        metadata={
            "name": "FareStructureElementRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    fare_structure_element_in_sequence_ref: (
        FareStructureElementInSequenceRef | None
    ) = field(
        default=None,
        metadata={
            "name": "FareStructureElementInSequenceRef",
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
    access_number: int | None = field(
        default=None,
        metadata={
            "name": "AccessNumber",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    start_of_validity: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "StartOfValidity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    end_of_validity: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "EndOfValidity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    validity_parameter_assignments: (
        CustomerPurchaseParameterAssignmentsRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "validityParameterAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
