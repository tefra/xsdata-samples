from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class DeckEntranceTypeEnumeration(StrEnum):
    """
    Allowed values for type of DECK ENTRANCE.

    Attributes:
        EXTERNAL: Door gives external access to VEHICLE.
        COMMUNICATING:
        INTERNAL:
    """

    EXTERNAL = "external"
    COMMUNICATING = "communicating"
    INTERNAL = "internal"
