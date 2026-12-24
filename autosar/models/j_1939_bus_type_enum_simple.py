from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class J1939BusTypeEnumSimple(StrEnum):
    """
    :cvar ISO_9141: ISO 9141 network
    :cvar J_1587: SAE J1587 network
    :cvar J_1850: SAE J1850 network
    :cvar J_1922: SAE J1922 network
    :cvar J_19391: SAE J1939 network #1, primary vehicle network
    :cvar J_193910: SAE J1939 network #10
    :cvar J_193911: SAE J1939 network #11
    :cvar J_19392: SAE J1939 network #2
    :cvar J_19393: SAE J1939 network #3
    :cvar J_19394: SAE J1939 network #4
    :cvar J_19395: SAE J1939 network #5
    :cvar J_19396: SAE J1939 network #6
    :cvar J_19397: SAE J1939 network #7
    :cvar J_19398: SAE J1939 network #8
    :cvar J_19399: SAE J1939 network #9
    :cvar OTHER: Manufacture Specified Port
    :cvar PROPRIETARY_1: Proprietary network #1
    :cvar PROPRIETARY_2: Proprietary network #2
    """

    ISO_9141 = "ISO-9141"
    J_1587 = "J-1587"
    J_1850 = "J-1850"
    J_1922 = "J-1922"
    J_19391 = "J-19391"
    J_193910 = "J-193910"
    J_193911 = "J-193911"
    J_19392 = "J-19392"
    J_19393 = "J-19393"
    J_19394 = "J-19394"
    J_19395 = "J-19395"
    J_19396 = "J-19396"
    J_19397 = "J-19397"
    J_19398 = "J-19398"
    J_19399 = "J-19399"
    OTHER = "OTHER"
    PROPRIETARY_1 = "PROPRIETARY-1"
    PROPRIETARY_2 = "PROPRIETARY-2"
