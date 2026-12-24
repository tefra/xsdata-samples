from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


class HydrogenRefuellingModeEnum1(StrEnum):
    GASEOUS_HYDROGEN350BAR_CAR = "gaseousHydrogen350barCar"
    GASEOUS_HYDROGEN350BAR_TRUCK = "gaseousHydrogen350barTruck"
    GASEOUS_HYDROGEN700BAR_CAR = "gaseousHydrogen700barCar"
    GASEOUS_HYDROGEN700BAR_TRUCK = "gaseousHydrogen700barTruck"
    LIQUID_HYDROGEN = "liquidHydrogen"
    CRYO_COMPRESSED_HYDROGREN = "cryoCompressedHydrogren"
    UNKNOWN = "unknown"
    OTHER = "other"
    EXTENDED = "_extended"
