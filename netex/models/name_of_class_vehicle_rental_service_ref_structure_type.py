from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehicleRentalServiceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    VehicleRentalService.
    """

    VEHICLE_RENTAL_SERVICE = "VehicleRentalService"
