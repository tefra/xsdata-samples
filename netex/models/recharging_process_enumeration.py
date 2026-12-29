from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class RechargingProcessEnumeration(StrEnum):
    """
    Allowed value for RECHARGING PROCESS. +v2.0.
    """

    CHANGE_BATTERIES = "changeBatteries"
    POWERCABLE = "powercable"
    PANTOGRAPH = "pantograph"
    OTHER = "other"
