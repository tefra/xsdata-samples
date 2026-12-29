from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehicleTypeAtPointRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    VehicleTypeAtPoint.
    """

    VEHICLE_TYPE_AT_POINT = "VehicleTypeAtPoint"
