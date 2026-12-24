from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DdsLivenessKindEnumSimple(StrEnum):
    """
    :cvar AUTOMATIC: See "LIVELINESS" chapter of DDS.
    :cvar MANUAL_BY_PARTICIPANT: See "LIVELINESS" chapter of DDS.
    :cvar MANUAL_BY_TOPIC: See "LIVELINESS" chapter of DDS.
    """

    AUTOMATIC = "AUTOMATIC"
    MANUAL_BY_PARTICIPANT = "MANUAL-BY-PARTICIPANT"
    MANUAL_BY_TOPIC = "MANUAL-BY-TOPIC"
