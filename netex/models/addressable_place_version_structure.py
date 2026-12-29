from __future__ import annotations

from dataclasses import dataclass, field

from .place_version_structure import PlaceVersionStructure
from .postal_address import PostalAddress
from .road_address import RoadAddress

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AddressablePlaceVersionStructure(PlaceVersionStructure):
    """
    Type for an ADDRESSABLE PLACE.

    Attributes:
        url: Default URL for ADDRESSABLE PLACE.
        image: Default image for ADDRESSABLE PLACE.
        postal_address:
        road_address: ADDRESS of a numbered building on a named road.
    """

    class Meta:
        name = "AddressablePlace_VersionStructure"

    url: str | None = field(
        default=None,
        metadata={
            "name": "Url",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    image: str | None = field(
        default=None,
        metadata={
            "name": "Image",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    postal_address: PostalAddress | None = field(
        default=None,
        metadata={
            "name": "PostalAddress",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    road_address: RoadAddress | None = field(
        default=None,
        metadata={
            "name": "RoadAddress",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
