from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class CurrentTypeEnumeration(StrEnum):
    """
    Values for Current Types +v1.2.2.
    """

    UNDEFINED = "undefined"
    VALUE_1_PHASE_AC = "1-PhaseAC"
    VALUE_3_PHASE_AC = "3-PhaseAC"
    DC = "DC"
