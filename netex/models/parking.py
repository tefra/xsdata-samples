from __future__ import annotations

from dataclasses import dataclass, field

from .parking_version_structure import ParkingVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Parking(ParkingVersionStructure):
    """
    A named place where Parking may be accessed.

    May be a building complex (e.g. a station) or an on-street location.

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
