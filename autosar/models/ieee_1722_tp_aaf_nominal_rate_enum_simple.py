from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class Ieee1722TpAafNominalRateEnumSimple(StrEnum):
    """
    :cvar VALUE_16_KHZ: 16 kHz
    :cvar VALUE_176_4_KHZ: 176.4 kHz
    :cvar VALUE_192_KHZ: 192 kHz
    :cvar VALUE_24_KHZ: 24 kHz
    :cvar VALUE_32_KHZ: 32 kHz
    :cvar VALUE_44_1_KHZ: 44.1 kHz
    :cvar VALUE_48_KHZ: 48 kHz
    :cvar VALUE_8_KHZ: 8 kHz
    :cvar VALUE_88_2_KHZ: 88.2 kHz
    :cvar VALUE_96_KHZ: 96 kHz
    :cvar USER: User specified
    """

    VALUE_16_KHZ = "16-KHZ"
    VALUE_176_4_KHZ = "176-4-KHZ"
    VALUE_192_KHZ = "192-KHZ"
    VALUE_24_KHZ = "24-KHZ"
    VALUE_32_KHZ = "32-KHZ"
    VALUE_44_1_KHZ = "44-1-KHZ"
    VALUE_48_KHZ = "48-KHZ"
    VALUE_8_KHZ = "8-KHZ"
    VALUE_88_2_KHZ = "88-2-KHZ"
    VALUE_96_KHZ = "96-KHZ"
    USER = "USER"
