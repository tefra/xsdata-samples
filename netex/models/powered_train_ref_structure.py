from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_powered_train_ref_structure_type import (
    NameOfClassPoweredTrainRefStructureType,
)
from .train_ref_structure import TrainRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PoweredTrainRefStructure(TrainRefStructure):
    """
    Type for a reference to a POWERED TRAIN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PoweredTrainRefStructure
    """

    name_of_ref_class: NameOfClassPoweredTrainRefStructureType = field(
        default=NameOfClassPoweredTrainRefStructureType.POWERED_TRAIN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
