from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .cell_ref import CellRef
from .customer_purchase_package_price_ref import (
    CustomerPurchasePackagePriceRef,
)
from .customer_purchase_package_price_versioned_child_structure import (
    CustomerPurchasePackagePriceVersionedChildStructure,
)
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerPurchasePackagePricesRelStructure(
    StrictContainmentAggregationStructure
):
    """
    Type for a list of CUSTOMER PURCHASE PACKAGE PRICEs.
    """

    class Meta:
        name = "customerPurchasePackagePrices_RelStructure"

    customer_purchase_package_price_ref_or_customer_purchase_package_price_or_cell_ref: Sequence[
        CustomerPurchasePackagePriceRef
        | CustomerPurchasePackagePriceVersionedChildStructure
        | CellRef
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "CustomerPurchasePackagePriceRef",
                    "type": CustomerPurchasePackagePriceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "CustomerPurchasePackagePrice",
                    "type": CustomerPurchasePackagePriceVersionedChildStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "CellRef",
                    "type": CellRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
