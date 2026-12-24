from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeObstacleAreaBaseTypeValue(StrEnum):
    AREA1 = "AREA1"
    AREA2 = "AREA2"
    AREA3 = "AREA3"
    AREA4 = "AREA4"
    OLS = "OLS"
    FAR77 = "FAR77"
    MANAGED = "MANAGED"
