from __future__ import annotations

from dataclasses import dataclass

from .parking_bay_version_structure import ParkingBayVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePoolingParkingBayVersionStructure(ParkingBayVersionStructure):
    """
    Type for VEHICLE POOLING PARKING BAY.
    """

    class Meta:
        name = "VehiclePoolingParkingBay_VersionStructure"
