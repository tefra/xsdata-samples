from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehicleServicePlaceAssignmentRefStructureType(StrEnum):
    TAXI_SERVICE_PLACE_ASSIGNMENT = "TaxiServicePlaceAssignment"
    VEHICLE_POOLING_PLACE_ASSIGNMENT = "VehiclePoolingPlaceAssignment"
    VEHICLE_SERVICE_PLACE_ASSIGNMENT = "VehicleServicePlaceAssignment"
    VEHICLE_SHARING_PLACE_ASSIGNMENT = "VehicleSharingPlaceAssignment"
