from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


class RegistrableAccessTypeEnum1(StrEnum):
    ALLOWED_FOREIGN_VEHICLE = "allowedForeignVehicle"
    ALLOWED_VEHICLE_FROM_GUEST_OF_RESIDENT = (
        "allowedVehicleFromGuestOfResident"
    )
    ALLOWED_VEHICLE_FROM_RESIDENT = "allowedVehicleFromResident"
    VEHICLE_FROM_DISABLED = "vehicleFromDisabled"
    EXTENDED = "_extended"
