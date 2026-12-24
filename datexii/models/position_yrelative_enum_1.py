from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


class PositionYRelativeEnum1(StrEnum):
    ABOVE = "above"
    ALIGNED_ON_THE_TOP_SIDE = "alignedOnTheTopSide"
    CENTRED = "centred"
    ALIGNED_ON_THE_BOTTOM_SIDE = "alignedOnTheBottomSide"
    BELOW = "below"
    EXTENDED = "_extended"
