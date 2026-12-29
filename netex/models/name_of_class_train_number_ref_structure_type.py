from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTrainNumberRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TrainNumber.
    """

    TRAIN_NUMBER = "TrainNumber"
