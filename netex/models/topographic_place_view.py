from __future__ import annotations

from dataclasses import dataclass

from .topographic_place_derived_view_structure import (
    TopographicPlaceDerivedViewStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TopographicPlaceView(TopographicPlaceDerivedViewStructure):
    """
    Simplified view of TOPOGRAPHIC PLACE.

    Data is derived through the relationship.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
