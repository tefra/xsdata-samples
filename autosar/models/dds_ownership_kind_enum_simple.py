from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DdsOwnershipKindEnumSimple(StrEnum):
    """
    :cvar EXCLUSIVE: See "OWNERSHIP" chapter of DDS.
    :cvar SHARED: See "OWNERSHIP" chapter of DDS.
    """

    EXCLUSIVE = "EXCLUSIVE"
    SHARED = "SHARED"
