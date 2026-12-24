from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class ParkingSupervisionEnum1(StrEnum):
    REMOTE = "remote"
    ON_SITE = "onSite"
    CONTROL_CENTRE_ON_SITE = "controlCentreOnSite"
    CONTROL_CENTRE_OFF_SITE = "controlCentreOffSite"
    PATROL = "patrol"
    NONE = "none"
    UNKNOWN = "unknown"
    OTHER = "other"
    EXTENDED = "_extended"
