from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassParkingAreaRefStructureType(StrEnum):
    PARKING_AREA = "ParkingArea"
    TAXI_PARKING_AREA = "TaxiParkingArea"
    VEHICLE_POOLING_PARKING_AREA = "VehiclePoolingParkingArea"
    VEHICLE_SHARING_PARKING_AREA = "VehicleSharingParkingArea"
