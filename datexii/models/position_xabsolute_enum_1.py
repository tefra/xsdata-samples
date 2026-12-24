from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


class PositionXAbsoluteEnum1(StrEnum):
    ON_LEFT = "onLeft"
    IN_THE_MIDDLE = "inTheMiddle"
    ON_RIGHT = "onRight"
    EXTENDED = "_extended"
