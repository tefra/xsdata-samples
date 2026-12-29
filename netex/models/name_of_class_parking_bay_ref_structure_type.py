from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassParkingBayRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    ParkingBay.
    """

    MONITORED_VEHICLE_SHARING_PARKING_BAY = "MonitoredVehicleSharingParkingBay"
    PARKING_BAY = "ParkingBay"
    RECHARGING_BAY = "RechargingBay"
    VEHICLE_POOLING_PARKING_BAY = "VehiclePoolingParkingBay"
    VEHICLE_SHARING_PARKING_BAY = "VehicleSharingParkingBay"
