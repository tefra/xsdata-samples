from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassHeadwayRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    Headway.
    """

    HEADWAY = "Headway"
