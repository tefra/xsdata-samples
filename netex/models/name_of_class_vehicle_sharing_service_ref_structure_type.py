from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehicleSharingServiceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    VehicleSharingService.
    """

    VEHICLE_SHARING_SERVICE = "VehicleSharingService"
