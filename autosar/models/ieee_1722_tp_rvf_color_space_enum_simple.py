from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class Ieee1722TpRvfColorSpaceEnumSimple(StrEnum):
    """
    :cvar BT_REC_601: BT Rec.601
    :cvar BT_REC_709: BT Rec.709
    :cvar GRAYSCALE: Grayscale
    :cvar ITU_BT_2020: ITU BT 2020
    :cvar SRGB: sRGB
    :cvar USER: User defined
    :cvar XYZ: XYZ
    :cvar YCBCR: YCbCr
    :cvar YCGCO: YCgCo
    :cvar YCM: YCM
    """

    BT_REC_601 = "BT-REC-601"
    BT_REC_709 = "BT-REC-709"
    GRAYSCALE = "GRAYSCALE"
    ITU_BT_2020 = "ITU-BT-2020"
    SRGB = "SRGB"
    USER = "USER"
    XYZ = "XYZ"
    YCBCR = "YCBCR"
    YCGCO = "YCGCO"
    YCM = "YCM"
