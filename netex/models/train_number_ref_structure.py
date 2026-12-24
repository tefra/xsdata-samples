from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_train_number_ref_structure_type import (
    NameOfClassTrainNumberRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainNumberRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassTrainNumberRefStructureType = field(
        default=NameOfClassTrainNumberRefStructureType.TRAIN_NUMBER,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
