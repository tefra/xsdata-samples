from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


class TravelTimeTypeEnum1(StrEnum):
    BEST = "best"
    ESTIMATED = "estimated"
    INSTANTANEOUS = "instantaneous"
    RECONSTITUTED = "reconstituted"
    PREDICTOR = "predictor"
    PROFILE = "profile"
    SUM = "sum"
    EXTENDED = "_extended"
