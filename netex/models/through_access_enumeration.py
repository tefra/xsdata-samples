from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ThroughAccessEnumeration(StrEnum):
    """
    The size of a train in relative terms.

    Attributes:
        NO_THROUGH_ACCESS: No through access to next carriage
        OPEN_ENTRANCE: Access to next carriage through open entrance
        DOOR: Access to next carriage through door that can be opened.
        UNKNOWN:
    """

    NO_THROUGH_ACCESS = "noThroughAccess"
    OPEN_ENTRANCE = "openEntrance"
    DOOR = "door"
    UNKNOWN = "unknown"
