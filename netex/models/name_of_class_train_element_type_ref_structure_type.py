from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTrainElementTypeRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TrainElementType.
    """

    TRACTIVE_ELEMENT_TYPE = "TractiveElementType"
    TRAILING_ELEMENT_TYPE = "TrailingElementType"
    TRAIN_ELEMENT_TYPE = "TrainElementType"
