from __future__ import annotations

from dataclasses import dataclass, field

from .pricing_service_versioned_structure import (
    PricingServiceVersionedStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PricingService(PricingServiceVersionedStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
