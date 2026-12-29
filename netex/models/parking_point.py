from __future__ import annotations

from dataclasses import dataclass, field

from .parking_point_version_structure import ParkingPointVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingPoint(ParkingPointVersionStructure):
    """
    A TIMING POINT where vehicles may stay unattended for a long time.

    A vehicle's return to park at a PARKING POINT marks the end of a BLOCK.

    Attributes:
        id: Identifier of a PARKING POINT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
