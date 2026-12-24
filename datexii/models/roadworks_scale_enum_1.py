from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


class RoadworksScaleEnum1(StrEnum):
    MAJOR = "major"
    MEDIUM = "medium"
    MINOR = "minor"
    EXTENDED = "_extended"
