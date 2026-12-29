from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehicleEquipmentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    VehicleEquipment.
    """

    ACCESS_VEHICLE_EQUIPMENT = "AccessVehicleEquipment"
    WHEELCHAIR_VEHICLE_EQUIPMENT = "WheelchairVehicleEquipment"
