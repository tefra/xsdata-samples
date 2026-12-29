from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehiclePoolingServiceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    VehiclePoolingService.
    """

    CAR_POOLING_SERVICE = "CarPoolingService"
    CHAUFFEURED_VEHICLE_SERVICE = "ChauffeuredVehicleService"
    TAXI_SERVICE = "TaxiService"
