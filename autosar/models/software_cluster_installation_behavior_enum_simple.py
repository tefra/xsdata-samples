from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class SoftwareClusterInstallationBehaviorEnumSimple(StrEnum):
    """
    :cvar CAN_BE_REMOVED: The enclosing SoftwareCluster can be removed
        from the target Machine or updated with a newer version.
    :cvar CANNOT_BE_REMOVED: The enclosing SoftwareCluster cannot be
        removed from the target Machine. It can only be updated with a
        newer version.
    """

    CAN_BE_REMOVED = "CAN-BE-REMOVED"
    CANNOT_BE_REMOVED = "CANNOT-BE-REMOVED"
