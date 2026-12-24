from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


class RefillPointStatusEnum2(StrEnum):
    AVAILABLE = "available"
    BLOCKED = "blocked"
    CHARGING = "charging"
    FAULTED = "faulted"
    INOPERATIVE = "inoperative"
    OCCUPIED = "occupied"
    OUT_OF_ORDER = "outOfOrder"
    OUT_OF_STOCK = "outOfStock"
    PLANNED = "planned"
    REMOVED = "removed"
    RESERVED = "reserved"
    UNAVAILABLE = "unavailable"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"
