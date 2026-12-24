from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class SupplyViewTypeEnum1(StrEnum):
    SPACE_VIEW = "spaceView"
    VEHICLE_VIEW = "vehicleView"
    EXTENDED = "_extended"
