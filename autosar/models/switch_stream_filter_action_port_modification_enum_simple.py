from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class SwitchStreamFilterActionPortModificationEnumSimple(StrEnum):
    """
    :cvar EXTEND: Extend the egress destination port vector of an
        Ethernet frame with the configured egress destination port(s).
        This corresponds to the union of the existing egress destination
        port vector and the configured egress destination port(s).
    :cvar LIMIT: Limit the egress destination port vector of an Ethernet
        frame to the configured egress destination port(s). This
        corresponds to the intersection of the existing egress
        destination port vector and the configured egress destination
        port(s).
    :cvar OVERWRITE: Overwrite the egress destination port vector of an
        Ethernet frame with the configured egress destination port(s).
        This results in the existing egress destination port vector
        being replaced by the configured egress destination port(s).
    """

    EXTEND = "EXTEND"
    LIMIT = "LIMIT"
    OVERWRITE = "OVERWRITE"
