from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


class StopPlaceComponentTypeEnumeration(StrEnum):
    """
    Enumeration of SITE COMPONENT Types.
    """

    QUAY = "quay"
    ACCESS_SPACE = "accessSpace"
    ENTRANCE = "entrance"
    BOARDING_POSITION = "boardingPosition"
    STOPPING_PLACE = "stoppingPlace"
