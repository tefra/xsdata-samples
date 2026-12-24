from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class FaultUrgencyEnum1(StrEnum):
    NORMAL = "normal"
    URGENT = "urgent"
    EXTREMELY_URGENT = "extremelyUrgent"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"
