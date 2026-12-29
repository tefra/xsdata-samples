from __future__ import annotations

from dataclasses import dataclass

from .fare_price_frame_ref_structure import FarePriceFrameRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FarePriceFrameRef(FarePriceFrameRefStructure):
    """
    Reference to a FARE PRICE FRAME.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
