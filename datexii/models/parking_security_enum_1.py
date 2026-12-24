from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class ParkingSecurityEnum1(StrEnum):
    SOCIAL_CONTROL = "socialControl"
    SECURITY_STAFF = "securityStaff"
    EXTERNAL_SECURITY = "externalSecurity"
    CCTV = "cctv"
    DOG = "dog"
    GUARD24HOURS = "guard24hours"
    LIGHTING = "lighting"
    FLOOD_LIGHT = "floodLight"
    FENCES = "fences"
    AREA_SEPERATED_FROM_SURROUNDINGS = "areaSeperatedFromSurroundings"
    NONE = "none"
    UNKNOWN = "unknown"
    OTHER = "other"
    EXTENDED = "_extended"
