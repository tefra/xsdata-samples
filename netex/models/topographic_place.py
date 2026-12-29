from __future__ import annotations

from dataclasses import dataclass, field

from .topographic_place_version_structure import (
    TopographicPlaceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TopographicPlace(TopographicPlaceVersionStructure):
    """
    A town, city, village, suburb, quarter or other name settlement within
    a country.

    Provides a Gazetteer of Transport related place names.

    Attributes:
        id: Identifier of TOPOGRAPHIC PLACE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
