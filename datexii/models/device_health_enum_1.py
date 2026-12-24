from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


class DeviceHealthEnum1(StrEnum):
    OK = "ok"
    NOT_OK = "notOk"
    FUNCTIONALITY_PARTLY_OK = "functionalityPartlyOk"
    INTERMITTENTLY_OK = "intermittentlyOk"
    ALARM = "alarm"
    NOT_RESPONDING = "notResponding"
    OFFLINE = "offline"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"
