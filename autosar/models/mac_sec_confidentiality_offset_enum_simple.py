from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class MacSecConfidentialityOffsetEnumSimple(StrEnum):
    """
    :cvar CONFIDENTIALITY_OFFSET_0: confidentiality offset of 0.
    :cvar CONFIDENTIALITY_OFFSET_30: confidentiality offset of 30.
    :cvar CONFIDENTIALITY_OFFSET_50: confidentiality offset of 50.
    """

    CONFIDENTIALITY_OFFSET_0 = "CONFIDENTIALITY-OFFSET--0"
    CONFIDENTIALITY_OFFSET_30 = "CONFIDENTIALITY-OFFSET--30"
    CONFIDENTIALITY_OFFSET_50 = "CONFIDENTIALITY-OFFSET--50"
