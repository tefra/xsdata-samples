from __future__ import annotations

from dataclasses import dataclass, field

from .customer_eligibility_versioned_child_structure import (
    CustomerEligibilityVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerEligibility(CustomerEligibilityVersionedChildStructure):
    """
    Whether a specific TRANSPORT CUSTOMER is eligible for a FARE PRODUCT
    with a specific validity Parameter.

    This may be subject to a particular VALIDITY CONDITION.

    Attributes:
        id: Identifier of CUSTOMER ELIGIBILITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
