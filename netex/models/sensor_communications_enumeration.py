from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SensorCommunicationsEnumeration(StrEnum):
    """
    Allowed values for Sensor Communications.
    """

    CABLE = "cable"
    WIFI = "wifi"
    OTHER = "other"
