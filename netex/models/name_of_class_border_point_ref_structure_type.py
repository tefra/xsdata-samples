from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassBorderPointRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    BorderPoint.
    """

    BORDER_POINT = "BorderPoint"
    POINT = "Point"
