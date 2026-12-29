from __future__ import annotations

from dataclasses import dataclass, field

from .parking_bay_status_enumeration import ParkingBayStatusEnumeration
from .parking_bay_status_ref import ParkingBayStatusRef
from .vehicle_sharing_parking_bay_version_structure import (
    VehicleSharingParkingBayVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MonitoredVehicleSharingParkingBayVersionStructure(
    VehicleSharingParkingBayVersionStructure
):
    """
    Type for MONITORED VEHICLE SHARING PARKING BAY.

    Attributes:
        status: Current status
        parking_bay_status_ref:
    """

    class Meta:
        name = "MonitoredVehicleSharingParkingBay_VersionStructure"

    status: ParkingBayStatusEnumeration | None = field(
        default=None,
        metadata={
            "name": "Status",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    parking_bay_status_ref: ParkingBayStatusRef | None = field(
        default=None,
        metadata={
            "name": "ParkingBayStatusRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
