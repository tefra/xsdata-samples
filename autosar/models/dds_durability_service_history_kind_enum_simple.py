from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DdsDurabilityServiceHistoryKindEnumSimple(StrEnum):
    """
    :cvar KEEP_ALL: See "DURABILITY_SERVICE" chapter of DDS.
    :cvar KEEP_LAST: See "DURABILITY_SERVICE" chapter of DDS.
    """

    KEEP_ALL = "KEEP-ALL"
    KEEP_LAST = "KEEP-LAST"
