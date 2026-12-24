from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


class PositionXRelativeEnum1(StrEnum):
    TO_THE_LEFT = "toTheLeft"
    ALIGNED_ON_THE_LEFT_SIDE = "alignedOnTheLeftSide"
    CENTRED = "centred"
    ALIGNED_ON_THE_RIGHT_SIDE = "alignedOnTheRightSide"
    TO_THE_RIGHT = "toTheRight"
    EXTENDED = "_extended"
