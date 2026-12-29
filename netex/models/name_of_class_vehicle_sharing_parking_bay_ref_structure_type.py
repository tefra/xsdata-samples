from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehicleSharingParkingBayRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    VehicleSharingParkingBay.
    """

    MONITORED_VEHICLE_SHARING_PARKING_BAY = "MonitoredVehicleSharingParkingBay"
    VEHICLE_SHARING_PARKING_BAY = "VehicleSharingParkingBay"
