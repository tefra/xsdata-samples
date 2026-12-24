from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class AccessRestrictionTypeEnum1(StrEnum):
    NO_ENTRY = "noEntry"
    NO_PASSING_WITHOUT_STOPPING = "noPassingWithoutStopping"
    USE_OF_AUDIBLE_WARNING_DEVICES_PROHIBITED = (
        "useOfAudibleWarningDevicesProhibited"
    )
    LANE_USAGE_PROHIBITED = "laneUsageProhibited"
    RESTRICTED_ACCESS = "restrictedAccess"
    EXTENDED = "_extended"
