from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class Ieee1722TpRvfPixelDepthEnumSimple(StrEnum):
    """
    :cvar VALUE_10: pixel depth 10
    :cvar VALUE_12: pixel depth 12
    :cvar VALUE_16: pixel depth 16
    :cvar VALUE_8: pixel depth 8
    :cvar USER: pixel depth user defined
    """

    VALUE_10 = "10"
    VALUE_12 = "12"
    VALUE_16 = "16"
    VALUE_8 = "8"
    USER = "USER"
