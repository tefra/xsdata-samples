from __future__ import annotations

from dataclasses import dataclass, field

from .fare_product_price_versioned_child_structure import (
    FareProductPriceVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareProductPrice(FareProductPriceVersionedChildStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
