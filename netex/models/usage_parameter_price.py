from __future__ import annotations

from dataclasses import dataclass, field

from .usage_parameter_price_versioned_child_structure import (
    UsageParameterPriceVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class UsageParameterPrice(UsageParameterPriceVersionedChildStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
