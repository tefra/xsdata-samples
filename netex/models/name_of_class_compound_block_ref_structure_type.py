from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassCompoundBlockRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    CompoundBlock.
    """

    COMPOUND_BLOCK = "CompoundBlock"
