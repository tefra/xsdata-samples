from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DdsDurabilityKindEnumSimple(StrEnum):
    """
    :cvar PERSISTENT: See "DURABILITY" chapter of DDS.
    :cvar TRANSIENT: See "DURABILITY" chapter of DDS.
    :cvar TRANSIENT_LOCAL: See "DURABILITY" chapter of DDS.
    :cvar VOLATILE: See "DURABILITY" chapter of DDS.
    """

    PERSISTENT = "PERSISTENT"
    TRANSIENT = "TRANSIENT"
    TRANSIENT_LOCAL = "TRANSIENT-LOCAL"
    VOLATILE = "VOLATILE"
