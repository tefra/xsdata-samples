from __future__ import annotations

from dataclasses import dataclass, field

from .parking_point_version_structure import ParkingPointVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GaragePoint(ParkingPointVersionStructure):
    """
    A subtype of PARKING POINT located in a GARAGE.

    Attributes:
        id: Identifier of GARAGE POINT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
