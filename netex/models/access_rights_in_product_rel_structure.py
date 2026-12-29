from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .access_right_in_product import AccessRightInProduct
from .access_right_in_product_ref import AccessRightInProductRef
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessRightsInProductRelStructure(StrictContainmentAggregationStructure):
    """
    Type for a list of ACCESS RIGHT IN PRODUCTs.
    """

    class Meta:
        name = "accessRightsInProduct_RelStructure"

    access_right_in_product_ref_or_access_right_in_product: Sequence[
        AccessRightInProductRef | AccessRightInProduct
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AccessRightInProductRef",
                    "type": AccessRightInProductRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "AccessRightInProduct",
                    "type": AccessRightInProduct,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
