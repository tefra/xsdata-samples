from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeCardinalDirectionBaseTypeValue(StrEnum):
    N = "N"
    NE = "NE"
    E = "E"
    SE = "SE"
    S = "S"
    SW = "SW"
    W = "W"
    NW = "NW"
    NNE = "NNE"
    ENE = "ENE"
    ESE = "ESE"
    SSE = "SSE"
    SSW = "SSW"
    WSW = "WSW"
    WNW = "WNW"
    NNW = "NNW"
