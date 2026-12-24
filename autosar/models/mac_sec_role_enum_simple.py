from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class MacSecRoleEnumSimple(StrEnum):
    """
    :cvar KEY_SERVER: Port acts in the KeyServer role
    :cvar PEER: Port acts in the peer role
    """

    KEY_SERVER = "KEY-SERVER"
    PEER = "PEER"
