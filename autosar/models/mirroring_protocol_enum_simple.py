from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class MirroringProtocolEnumSimple(StrEnum):
    """
    :cvar NONE: mirroringProtocol is not used
    :cvar VERSION_1: version1 of the mirroringProtocol is used
    """

    NONE = "NONE"
    VERSION_1 = "VERSION-1"
