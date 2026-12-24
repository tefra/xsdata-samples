from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


class EmissionTypeEnum1(StrEnum):
    CO2 = "co2"
    NOX = "nox"
    PM = "pm"
    EXTENDED = "_extended"
