from __future__ import annotations

from dataclasses import dataclass

from .topographic_place_ref_structure import TopographicPlaceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TopographicPlaceRef(TopographicPlaceRefStructure):
    """
    Reference to a TOPOGRAPHIC PLACE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
