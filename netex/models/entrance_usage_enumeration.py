from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class EntranceUsageEnumeration(StrEnum):
    """
    Allowed values for type of DECK ENTRANCE Usage..
    """

    ENTRY_AND_EXIT = "entryAndExit"
    ENTRY = "entry"
    EXIT = "exit"
    EMERGENCY_EXIT = "emergencyExit"
