from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_train_ref_structure_type import (
    NameOfClassTrainRefStructureType,
)
from .vehicle_type_ref_structure import VehicleTypeRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainRefStructure(VehicleTypeRefStructure):
    """
    Type for a reference to a TRAIN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TrainRefStructure
    """

    name_of_ref_class: NameOfClassTrainRefStructureType = field(
        default=NameOfClassTrainRefStructureType.TRAIN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
