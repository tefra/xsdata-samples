from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class MacSecCapabilityEnumSimple(StrEnum):
    """
    :cvar INTERGRITY_AND_CONFIDENTIALITY: Option that ensures
        confidentiality and integrity
    :cvar INTERGRITY_WITHOUT_CONFIDENTIALITY: Option that ensures
        integrity without confidentiality
    """

    INTERGRITY_AND_CONFIDENTIALITY = "INTERGRITY-AND-CONFIDENTIALITY"
    INTERGRITY_WITHOUT_CONFIDENTIALITY = "INTERGRITY-WITHOUT-CONFIDENTIALITY"
