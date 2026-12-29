from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .customer_purchase_parameter_assignment import (
    CustomerPurchaseParameterAssignment,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerPurchaseParameterAssignmentsRelStructure(
    ContainmentAggregationStructure
):
    """
    Type for a list of CUSTOMER PURCHASE PARAMETER ASSIGNMENT.

    Attributes:
        customer_purchase_parameter_assignment: A VALIDITY PARAMETER
            ASSIGNMENT specifying practical parameters for a CUSTOMER
            PURCHASE PACKAGE, chosen from those available for a given
            fare structure (e.g. the origin or destination zone in a
            zone-counting system).
    """

    class Meta:
        name = "customerPurchaseParameterAssignments_RelStructure"

    customer_purchase_parameter_assignment: Sequence[
        CustomerPurchaseParameterAssignment
    ] = field(
        default_factory=list,
        metadata={
            "name": "CustomerPurchaseParameterAssignment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
