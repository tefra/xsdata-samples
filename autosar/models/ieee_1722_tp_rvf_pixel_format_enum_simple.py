from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class Ieee1722TpRvfPixelFormatEnumSimple(StrEnum):
    """
    :cvar VALUE_4_1_1: pixel format 4:1:1
    :cvar VALUE_4_2_0: pixel format 4:2:0
    :cvar VALUE_4_2_2: pixel format 4:2:2
    :cvar VALUE_4_2_2_4: pixel format 4:2:2:4
    :cvar VALUE_4_4_4: pixel format 4:4:4
    :cvar VALUE_4_4_4_4: pixel format 4:4:4:4
    :cvar BAYER_BGGR: pixel format Bayer bggr
    :cvar BAYER_GBRG: pixel format Bayer gbrg
    :cvar BAYER_GRBG: pixel format Bayer grbg
    :cvar BAYER_RGGB: pixel format Bayer rggb
    :cvar MONOCHROME: pixel format Monochrome
    :cvar USER: pixel format User defined
    """

    VALUE_4_1_1 = "4-1-1"
    VALUE_4_2_0 = "4-2-0"
    VALUE_4_2_2 = "4-2-2"
    VALUE_4_2_2_4 = "4-2-2-4"
    VALUE_4_4_4 = "4-4-4"
    VALUE_4_4_4_4 = "4-4-4-4"
    BAYER_BGGR = "BAYER-BGGR"
    BAYER_GBRG = "BAYER-GBRG"
    BAYER_GRBG = "BAYER-GRBG"
    BAYER_RGGB = "BAYER-RGGB"
    MONOCHROME = "MONOCHROME"
    USER = "USER"
