from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_train_component_ref_structure_type import (
    NameOfClassTrainComponentRefStructureType,
)
from .ordered_version_of_object_ref_structure import (
    OrderedVersionOfObjectRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainComponentRefStructure(OrderedVersionOfObjectRefStructure):
    """
    Type for a reference to a TRAIN COMPONENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TrainComponentRefStructure
    """

    name_of_ref_class: NameOfClassTrainComponentRefStructureType = field(
        default=NameOfClassTrainComponentRefStructureType.TRAIN_COMPONENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
