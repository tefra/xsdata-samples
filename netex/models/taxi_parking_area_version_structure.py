from __future__ import annotations

from dataclasses import dataclass

from .parking_area_version_structure import ParkingAreaVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TaxiParkingAreaVersionStructure(ParkingAreaVersionStructure):
    """
    Type for TAXI PARKING AREA.
    """

    class Meta:
        name = "TaxiParkingArea_VersionStructure"
