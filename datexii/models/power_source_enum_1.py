from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


class PowerSourceEnum1(StrEnum):
    BATTERY = "battery"
    GENERATOR = "generator"
    HYDRO = "hydro"
    MAINS = "mains"
    SOLAR = "solar"
    WIND = "wind"
    EXTENDED = "_extended"
