from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehicleChargingEquipmentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    VehicleChargingEquipment.
    """

    VEHICLE_CHARGING_EQUIPMENT = "VehicleChargingEquipment"
