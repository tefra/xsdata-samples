from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehicleServicePartRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    VehicleServicePart.
    """

    VEHICLE_SERVICE_PART = "VehicleServicePart"
