from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class CanAddressingModeTypeSimple(StrEnum):
    """
    :cvar EXTENDED: Extended 29-bit-identifiers are used (CAN 2.0B)
    :cvar MIXED: The type of CANIDs can be both Standard or Extended.
    :cvar STANDARD: Standard 11-bit-identifiers are used (CAN 2.0A)
    """

    EXTENDED = "EXTENDED"
    MIXED = "MIXED"
    STANDARD = "STANDARD"
