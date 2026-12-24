from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SensorCommunicationsEnumeration(StrEnum):
    CABLE = "cable"
    WIFI = "wifi"
    OTHER = "other"
