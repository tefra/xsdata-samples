from __future__ import annotations

from dataclasses import dataclass, field

from .taxi_parking_area_version_structure import (
    TaxiParkingAreaVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TaxiParkingArea(TaxiParkingAreaVersionStructure):
    """
    A specific area where any taxi is able to safely park for a long
    period. +v1.2.2.

    Attributes:
        id: Identifier of TAXI PARKING AREA.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
