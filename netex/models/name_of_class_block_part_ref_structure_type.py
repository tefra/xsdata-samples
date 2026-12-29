from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassBlockPartRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    BlockPart.
    """

    BLOCK_PART = "BlockPart"
    TRAIN_BLOCK_PART = "TrainBlockPart"
