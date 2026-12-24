from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class RegulationEnum1(StrEnum):
    PERMITTED = "permitted"
    PROHIBITED = "prohibited"
    PUNISHABLE = "punishable"
    SEASONAL_HETEROGENEOUS = "seasonalHeterogeneous"
    PERMITTED_ONLY_AT_PARTICULAR_TIMES = "permittedOnlyAtParticularTimes"
    PERMITTED_ONLY_ON_PARTICULAR_AREAS = "permittedOnlyOnParticularAreas"
    PROHIBITED_AT_PARTICULAR_TIMES = "prohibitedAtParticularTimes"
    PROHIBITED_ON_PARTICULAR_AREAS = "prohibitedOnParticularAreas"
    ONLY_ON_REQUEST = "onlyOnRequest"
    HETEROGENEOUS = "heterogeneous"
    ONLY_OUTSIDE_BUILDINGS = "onlyOutsideBuildings"
    ONLY_INSIDE_BUILDINGS = "onlyInsideBuildings"
    UNSPECIFIED = "unspecified"
    UNKNOWN = "unknown"
    OTHER = "other"
    EXTENDED = "_extended"
