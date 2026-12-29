from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class BedTypeEnumeration(StrEnum):
    """
    Allowed values for TYPE OF BED. +v2.0.
    """

    SINGLE_BED = "singleBed"
    DOUBLE_BED = "doubleBed"
    BED_FOR_CHILD = "bedForChild"
    COT = "cot"
    BOTTOM_BUNK = "bottomBunk"
    MIDDLE_BUNK = "middleBunk"
    TOP_BUNK = "topBunk"
    HAMMOCK = "hammock"
    OTHER = "other"
