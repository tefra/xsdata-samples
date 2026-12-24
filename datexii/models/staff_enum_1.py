from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class StaffEnum1(StrEnum):
    STAFFED = "staffed"
    UNSTAFFED = "unstaffed"
    TEMPORARY = "temporary"
    EXTENDED = "_extended"
