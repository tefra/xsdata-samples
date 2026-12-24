from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class SoftwarePackageActionTypeEnumSimple(StrEnum):
    """
    :cvar INSTALL: Do a clean installation of a SoftwareCluster.
    :cvar REMOVE: Remove a SoftwareCluster.
    :cvar UPDATE: Update a previously installed SoftwareCluster.
    :cvar UPDATE_CONFIGURATION: Execute a configuration update.
    """

    INSTALL = "INSTALL"
    REMOVE = "REMOVE"
    UPDATE = "UPDATE"
    UPDATE_CONFIGURATION = "UPDATE-CONFIGURATION"
