from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_train_element_type_ref_structure_type import (
    NameOfClassTrainElementTypeRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainElementTypeRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a TRAIN ELEMENT TYPE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TrainElementTypeRefStructure
    """

    name_of_ref_class: NameOfClassTrainElementTypeRefStructureType = field(
        default=NameOfClassTrainElementTypeRefStructureType.TRAIN_ELEMENT_TYPE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
