from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


class OperationalDeviceStateEnum1(StrEnum):
    MAINTENANCE_MODE = "maintenanceMode"
    ON = "on"
    OFF = "off"
    POWER_SAFE_MODE = "powerSafeMode"
    SPECIAL_MODE = "specialMode"
    TEMPORARILY_DEACTIVATED = "temporarilyDeactivated"
    PERMANENTLY_DEACTIVATED = "permanentlyDeactivated"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"
