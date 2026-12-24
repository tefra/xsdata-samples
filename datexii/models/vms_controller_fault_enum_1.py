from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


class VmsControllerFaultEnum1(StrEnum):
    COMMUNICATIONS_FAILURE = "communicationsFailure"
    POWER_FAILURE = "powerFailure"
    UNKNOWN = "unknown"
    OTHER = "other"
    EXTENDED = "_extended"
