from __future__ import annotations

from dataclasses import dataclass

from .parking_area_version_structure import ParkingAreaVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleSharingParkingAreaVersionStructure(ParkingAreaVersionStructure):
    """
    Type for VEHICLE SHARING PARKING AREA.
    """

    class Meta:
        name = "VehicleSharingParkingArea_VersionStructure"
