from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_compound_train_ref_structure_type import (
    NameOfClassCompoundTrainRefStructureType,
)
from .vehicle_type_ref_structure import VehicleTypeRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CompoundTrainRefStructure(VehicleTypeRefStructure):
    """
    Type for a reference to a COMPOUND TRAIN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CompoundTrainRefStructure
    """

    name_of_ref_class: NameOfClassCompoundTrainRefStructureType = field(
        default=NameOfClassCompoundTrainRefStructureType.COMPOUND_TRAIN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
