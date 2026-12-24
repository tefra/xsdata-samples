from __future__ import annotations

from dataclasses import dataclass, field

from .preassigned_fare_product_version_structure import (
    PreassignedFareProductVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PreassignedFareProduct(PreassignedFareProductVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
