from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


class TrafficStatusEnum1(StrEnum):
    STATIONARY = "stationary"
    QUEUING = "queuing"
    SLOW = "slow"
    HEAVY = "heavy"
    UNSPECIFIED_ABNORMAL = "unspecifiedAbnormal"
    FREE_FLOW = "freeFlow"
    UNKNOWN = "unknown"
    OTHER = "other"
    EXTENDED = "_extended"
