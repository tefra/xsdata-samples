from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class Ieee1722TpCrfPullEnumSimple(StrEnum):
    """
    :cvar VALUE_1_0: Multiply base_frequency field by 1.0
    :cvar VALUE_1_001: Multiply base_frequency field by 1.001
    :cvar VALUE_1_1_001: Multiply base_frequency field by 1/1.001
    :cvar VALUE_1_8: Multiply base_frequency field by 1/8
    :cvar VALUE_24_25: Multiply base_frequency field by 24/25
    :cvar VALUE_25_24: Multiply base_frequency field by 25/24
    """

    VALUE_1_0 = "1-0"
    VALUE_1_001 = "1-001"
    VALUE_1_1_001 = "1-1-001"
    VALUE_1_8 = "1-8"
    VALUE_24_25 = "24-25"
    VALUE_25_24 = "25-24"
