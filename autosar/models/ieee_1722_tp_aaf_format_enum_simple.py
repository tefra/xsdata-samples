from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class Ieee1722TpAafFormatEnumSimple(StrEnum):
    """
    :cvar AES_3_32_BIT: AES3_32BIT, 32-bit AES3 format, AES3
    :cvar FLOAT_32_BIT: FLOAT_32BIT, 32bit floating, PCM
    :cvar INT_16_BIT: INT_16BIT, 16 bit integer, PCM
    :cvar INT_24_BIT: INT_24BIT, 24 bit integer, PCM
    :cvar INT_32_BIT: INT_32BIT, 32bit integer, PCM
    :cvar USER: USER, user specific, PCM
    """

    AES_3_32_BIT = "AES-3-32-BIT"
    FLOAT_32_BIT = "FLOAT-32-BIT"
    INT_16_BIT = "INT-16-BIT"
    INT_24_BIT = "INT-24-BIT"
    INT_32_BIT = "INT-32-BIT"
    USER = "USER"
