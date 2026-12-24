from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class AccessTypeEnum1(StrEnum):
    ENTRY_AND_EXIT = "entryAndExit"
    ENTRY_ONLY = "entryOnly"
    EXIT_ONLY = "exitOnly"
    REVERSIBLE = "reversible"
    EXTENDED = "_extended"
