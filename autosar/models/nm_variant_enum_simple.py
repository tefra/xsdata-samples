from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class NmVariantEnumSimple(StrEnum):
    """
    :cvar FULL: AUTOSAR NM is available
    :cvar LIGHT: No AUTOSAR NM is available, but functionality to shut
        down a channel
    :cvar NONE: No NM available
    :cvar PASSIVE: AUTOSAR NM running in passive mode available
    :cvar SLAVE_ACTIVE: No NM is available. This is used for e.g. LIN
        slaves
    :cvar SLAVE_PASSIVE: No NM is available. This used for e.g. Ethernet
        communication channels with OA TC10 compliant hardware
    """

    FULL = "FULL"
    LIGHT = "LIGHT"
    NONE = "NONE"
    PASSIVE = "PASSIVE"
    SLAVE_ACTIVE = "SLAVE-ACTIVE"
    SLAVE_PASSIVE = "SLAVE-PASSIVE"
