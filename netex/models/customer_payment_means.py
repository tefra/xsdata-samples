from __future__ import annotations

from dataclasses import dataclass, field

from .customer_payment_means_versioned_child_structure import (
    CustomerPaymentMeansVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerPaymentMeans(CustomerPaymentMeansVersionedChildStructure):
    """
    A registered means with which a TRANSPORT CUSTOMER wishes to make
    payments for a CUSTOMER ACCOUNT, e.g. by nominated EMV card. +v1.2.2.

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
