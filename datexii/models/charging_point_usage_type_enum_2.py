from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


class ChargingPointUsageTypeEnum2(StrEnum):
    ELECTRIC_BOAT = "electricBoat"
    ELECTRIC_BIKE = "electricBike"
    ELECTRICAL_DEVICES = "electricalDevices"
    ELECTRIC_MOTORCYCLE = "electricMotorcycle"
    ELECTRIC_VEHICLE = "electricVehicle"
    LORRY_POWER_CONSUMPTION = "lorryPowerConsumption"
    MOTORHOME_OR_CARAVAN_SUPPLY = "motorhomeOrCaravanSupply"
    OVERHEAD_LINE_DRIVEN_VEHICLES = "overheadLineDrivenVehicles"
    OTHER = "other"
    EXTENDED = "_extended"
