from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class PowerCouplingTypeEnumeration(StrEnum):
    """
    Values for Power Coupling Types +v1.2.2.

    Attributes:
        UNDEFINED:
        PLUG:
        PANTOGRAPH_ABOVE: DEPRECATED. Will be pantograph. -v2.0
        PANTOGRAPH:
        INDUCTION:
        OTHER:
    """

    UNDEFINED = "undefined"
    PLUG = "plug"
    PANTOGRAPH_ABOVE = "pantographAbove"
    PANTOGRAPH = "pantograph"
    INDUCTION = "induction"
    OTHER = "other"
