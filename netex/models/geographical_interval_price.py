from __future__ import annotations

from dataclasses import dataclass, field

from .geographical_interval_price_versioned_child_structure import (
    GeographicalIntervalPriceVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GeographicalIntervalPrice(
    GeographicalIntervalPriceVersionedChildStructure
):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
