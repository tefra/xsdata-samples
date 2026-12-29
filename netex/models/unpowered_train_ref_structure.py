from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_unpowered_train_ref_structure_type import (
    NameOfClassUnpoweredTrainRefStructureType,
)
from .train_ref_structure import TrainRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class UnpoweredTrainRefStructure(TrainRefStructure):
    """
    Type for a reference to a UNPOWERED TRAIN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            UnpoweredTrainRefStructure
    """

    name_of_ref_class: NameOfClassUnpoweredTrainRefStructureType = field(
        default=NameOfClassUnpoweredTrainRefStructureType.UNPOWERED_TRAIN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
