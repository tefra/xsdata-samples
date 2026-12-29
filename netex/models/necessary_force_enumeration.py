from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NecessaryForceEnumeration(StrEnum):
    """
    Allowed values for the necessary force to open a door.
    """

    NO_FORCE = "noForce"
    LIGHT_FORCE = "lightForce"
    MEDIUM_FORCE = "mediumForce"
    HEAVY_FORCE = "heavyForce"
    UNKNOWN = "unknown"
