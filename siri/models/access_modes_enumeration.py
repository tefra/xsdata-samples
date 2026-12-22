from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


class AccessModesEnumeration(StrEnum):
    """
    Allowed categroies of access to STOP PLACE.
    """

    FOOT = "foot"
    BICYCLE = "bicycle"
    CAR = "car"
    TAXI = "taxi"
    SHUTTLE = "shuttle"
