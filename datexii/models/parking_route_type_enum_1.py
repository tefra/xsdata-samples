from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class ParkingRouteTypeEnum1(StrEnum):
    PEDESTRIAN = "pedestrian"
    BICYCLE = "bicycle"
    LORRY = "lorry"
    OTHER = "other"
    EXTENDED = "_extended"
