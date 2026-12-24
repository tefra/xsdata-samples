from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class FuelTypeEnumExtensionType(StrEnum):
    CNG = "cng"
    FUEL_CELL = "fuelCell"
    NG = "ng"
    PHEV = "phev"
    REEV = "reev"
