from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ThroughAccessEnumeration(StrEnum):
    NO_THROUGH_ACCESS = "noThroughAccess"
    OPEN_ENTRANCE = "openEntrance"
    DOOR = "door"
    UNKNOWN = "unknown"
