from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


class RelativePositionOnCarriagewayEnum1(StrEnum):
    IN_THE_CENTRE = "inTheCentre"
    ON_THE_LEFT = "onTheLeft"
    ON_THE_RIGHT = "onTheRight"
    EXTENDED = "_extended"
