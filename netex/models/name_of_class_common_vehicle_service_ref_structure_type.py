from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassCommonVehicleServiceRefStructureType(StrEnum):
    CAR_POOLING_SERVICE = "CarPoolingService"
    CHAUFFEURED_VEHICLE_SERVICE = "ChauffeuredVehicleService"
    TAXI_SERVICE = "TaxiService"
    VEHICLE_RENTAL_SERVICE = "VehicleRentalService"
    VEHICLE_SHARING_SERVICE = "VehicleSharingService"
