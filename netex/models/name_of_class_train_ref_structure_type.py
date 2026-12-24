from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTrainRefStructureType(StrEnum):
    POWERED_TRAIN = "PoweredTrain"
    TRAIN = "Train"
    UNPOWERED_TRAIN = "UnpoweredTrain"
