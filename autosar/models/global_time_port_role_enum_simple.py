from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class GlobalTimePortRoleEnumSimple(StrEnum):
    """
    :cvar DYNAMIC: Time Slave or Time Master port behavior at runtime.
    :cvar TIME_MASTER: timeMaster port behavior
    :cvar TIME_SLAVE: TimeSlave port behavior
    """

    DYNAMIC = "DYNAMIC"
    TIME_MASTER = "TIME-MASTER"
    TIME_SLAVE = "TIME-SLAVE"
