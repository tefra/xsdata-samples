from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


class FaultImpactOnDataEnum1(StrEnum):
    DOWNLOAD_FAILED = "downloadFailed"
    INTERMITTENT_DATA = "intermittentData"
    NO_DATA = "noData"
    UNRELIABLE_DATA = "unreliableData"
    UNSPECIFIED = "unspecified"
    EXTENDED = "_extended"
