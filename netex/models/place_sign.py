from __future__ import annotations

from dataclasses import dataclass, field

from .place_sign_structure import PlaceSignStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PlaceSign(PlaceSignStructure):
    """
    Sign with Place name for a PLACE.

    E.g. 'Waterloo'.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
