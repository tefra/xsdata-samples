from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


class AccessibilityEnum2(StrEnum):
    BARRIER_FREE_ACCESSIBLE = "barrierFreeAccessible"
    DISABILITY_ACCESSIBLE = "disabilityAccessible"
    WHEEL_CHAIR_ACCESSIBLE = "wheelChairAccessible"
    DISABILITY_FACILITIES = "disabilityFacilities"
    ORIENTATION_SYSTEM_FOR_BLIND_PEOPLE = "orientationSystemForBlindPeople"
    MARKING = "marking"
    NONE = "none"
    UNKNOWN = "unknown"
    OTHER = "other"
    EXTENDED = "_extended"
