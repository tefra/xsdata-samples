from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassMobilityServiceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    MobilityService.
    """

    CAR_POOLING_SERVICE = "CarPoolingService"
    CHAUFFEURED_VEHICLE_SERVICE = "ChauffeuredVehicleService"
    ONLINE_SERVICE = "OnlineService"
    TAXI_SERVICE = "TaxiService"
    VEHICLE_RENTAL_SERVICE = "VehicleRentalService"
    VEHICLE_SHARING_SERVICE = "VehicleSharingService"
