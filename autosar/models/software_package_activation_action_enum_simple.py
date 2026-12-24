from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class SoftwarePackageActivationActionEnumSimple(StrEnum):
    """
    :cvar NOTHING: The installation has no immediate consequences in
        terms of other software on the target.
    :cvar REBOOT: Reboot the whole Machine.
    :cvar RESTART_APPLICATION: Restart the application software on the
        target Machine.
    """

    NOTHING = "NOTHING"
    REBOOT = "REBOOT"
    RESTART_APPLICATION = "RESTART-APPLICATION"
