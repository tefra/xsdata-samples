from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class ParkingSpaceOccupancyDetectionEnum1(StrEnum):
    VISUAL = "visual"
    ANPR = "anpr"
    IMAGE_ANALYTICS = "imageAnalytics"
    VIDEO_ANALYTICS = "videoAnalytics"
    VIDEO_SPACE = "videoSpace"
    SPACE_SENSOR = "spaceSensor"
    USER_DECLARATION = "userDeclaration"
    BALANCING = "balancing"
    MODEL_BASED = "modelBased"
    NONE = "none"
    UNKNOWN = "unknown"
    OTHER = "other"
    EXTENDED = "_extended"
