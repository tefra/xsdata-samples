from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class OsArtiAdapterLaunchBehaviorEnumSimple(StrEnum):
    """
    :cvar DO_NOT_INCLUDE: Do not include the OS/ARTI Adapter when
        building the system.
    :cvar INCLUDE_BUT_DO_NOT_START: Include the OS/ARTI Adapter when
        building the system but do not start it automatically.
    :cvar START_ON_BOOT: Include the OS/ARTI Adapter when building the
        system and start it when booting the system.
    """

    DO_NOT_INCLUDE = "DO-NOT-INCLUDE"
    INCLUDE_BUT_DO_NOT_START = "INCLUDE-BUT-DO-NOT-START"
    START_ON_BOOT = "START-ON-BOOT"
