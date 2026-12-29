from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehicleEquipmentProfileRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    VehicleEquipmentProfile.
    """

    RECHARGING_EQUIPMENT_PROFILE = "RechargingEquipmentProfile"
    VEHICLE_EQUIPMENT_PROFILE = "VehicleEquipmentProfile"
