from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DdsHistoryKindEnumSimple(StrEnum):
    """
    :cvar KEEP_ALL: See "HISTORY" chapter of DDS.
    :cvar KEEP_LAST: See "HISTORY" chapter of DDS.
    """

    KEEP_ALL = "KEEP-ALL"
    KEEP_LAST = "KEEP-LAST"
