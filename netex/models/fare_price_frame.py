from __future__ import annotations

from dataclasses import dataclass, field

from .fare_price_frame_version_frame_structure import (
    FarePriceFrameVersionFrameStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FarePriceFrame(FarePriceFrameVersionFrameStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
