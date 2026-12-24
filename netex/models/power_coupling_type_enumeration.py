from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class PowerCouplingTypeEnumeration(StrEnum):
    UNDEFINED = "undefined"
    PLUG = "plug"
    PANTOGRAPH_ABOVE = "pantographAbove"
    PANTOGRAPH = "pantograph"
    INDUCTION = "induction"
    OTHER = "other"
