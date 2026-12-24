from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


class EnergySourceEnum2(StrEnum):
    ALL = "all"
    BATTERY = "battery"
    BIODIESEL = "biodiesel"
    DIESEL = "diesel"
    DIESEL_BATTERY_HYBRID = "dieselBatteryHybrid"
    ETHANOL = "ethanol"
    HYDROGEN = "hydrogen"
    LIQUID_GAS = "liquidGas"
    LPG = "lpg"
    METHANE = "methane"
    PETROL = "petrol"
    PETROL95_OCTANE = "petrol95Octane"
    PETROL98_OCTANE = "petrol98Octane"
    PETROL_BATTERY_HYBRID = "petrolBatteryHybrid"
    PETROL_LEADED = "petrolLeaded"
    PETROL_UNLEADED = "petrolUnleaded"
    UNKNOWN = "unknown"
    OTHER = "other"
    EXTENDED = "_extended"
