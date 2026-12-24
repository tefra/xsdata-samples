from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class Ieee1722TpAafAes3DataTypeEnumSimple(StrEnum):
    """
    :cvar IEC_61937: Data type reference is IEC 61937-2
    :cvar PCM: Data type is PCM
    :cvar SMPTE_338: Data type reference is SMPTE ST 338
    :cvar UNSPECIFIED: Data type not specified
    :cvar VENDOR: Data type reference is defined by vendor
    """

    IEC_61937 = "IEC-61937"
    PCM = "PCM"
    SMPTE_338 = "SMPTE-338"
    UNSPECIFIED = "UNSPECIFIED"
    VENDOR = "VENDOR"
