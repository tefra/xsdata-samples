from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


class TpegLoc01SimplePointLocationSubtypeEnum1(StrEnum):
    INTERSECTION = "intersection"
    NON_LINKED_POINT = "nonLinkedPoint"
    EXTENDED = "_extended"
