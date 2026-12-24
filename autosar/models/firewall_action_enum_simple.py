from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class FirewallActionEnumSimple(StrEnum):
    """
    :cvar ALLOW: Firewall allows the communication
    :cvar BLOCK: Firewall blocks the communication
    """

    ALLOW = "ALLOW"
    BLOCK = "BLOCK"
