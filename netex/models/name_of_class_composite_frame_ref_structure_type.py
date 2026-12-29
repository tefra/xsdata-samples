from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassCompositeFrameRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    CompositeFrame.
    """

    COMPOSITE_FRAME = "CompositeFrame"
