from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class SuspendToRamAwarenessEnumSimple(StrEnum):
    """
    :cvar SUSPEND_TO_RAM_AWARE: The Executable is notified of suspend-
        to-RAM activity and can prepare accordingly.
    :cvar SUSPEND_TO_RAM_NOT_SUPPORTED: The Executable does not support
        suspend-to-RAM.
    :cvar SUSPEND_TO_RAM_TOLERANT: The Executable is not notified of
        suspend-to-RAM activity and seamlessly handles suspend-to-RAM
        activities.
    """

    SUSPEND_TO_RAM_AWARE = "SUSPEND-TO-RAM-AWARE"
    SUSPEND_TO_RAM_NOT_SUPPORTED = "SUSPEND-TO-RAM-NOT-SUPPORTED"
    SUSPEND_TO_RAM_TOLERANT = "SUSPEND-TO-RAM-TOLERANT"
