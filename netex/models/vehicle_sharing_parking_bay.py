from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_sharing_parking_bay_version_structure import (
    VehicleSharingParkingBayVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleSharingParkingBay(VehicleSharingParkingBayVersionStructure):
    """
    A spot in the PARKING AREA dedicated to vehicle sharing or rental.
    +v1.2.2.

    Attributes:
        id: Identifier of VEHICLE SHARING PARKING BAY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
