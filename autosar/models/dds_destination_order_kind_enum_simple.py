from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DdsDestinationOrderKindEnumSimple(StrEnum):
    """
    :cvar BY_RECEPTION_TIMESTAMP: See "DESTINATION_ORDER" chapter of
        DDS.
    :cvar BY_SOURCE_TIMESTAMP: See "DESTINATION_ORDER" chapter of DDS.
    """

    BY_RECEPTION_TIMESTAMP = "BY-RECEPTION-TIMESTAMP"
    BY_SOURCE_TIMESTAMP = "BY-SOURCE-TIMESTAMP"
