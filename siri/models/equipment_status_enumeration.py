from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


class EquipmentStatusEnumeration(StrEnum):
    """
    Availabilityload status of a EQUIPMENT.
    """

    UNKNOWN = "unknown"
    AVAILABLE = "available"
    NOT_AVAILABLE = "notAvailable"
