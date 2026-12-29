from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ClimateControlEnumeration(StrEnum):
    """
    Allowed values for Climate Control Facility.
    """

    UNKNOWN = "unknown"
    NONE = "none"
    AIR_CONDITIONING = "airConditioning"
    HEATING = "heating"
    NO_CONDITIONING = "noConditioning"
    WINDOWS_CAN_BE_OPENED = "windowsCanBeOpened"
    SEALED_WINDOWS = "sealedWindows"
    OTHER = "other"
