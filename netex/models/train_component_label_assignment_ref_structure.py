from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_ref_structure import AssignmentRefStructure
from .name_of_class_train_component_label_assignment_ref_structure_type import (
    NameOfClassTrainComponentLabelAssignmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainComponentLabelAssignmentRefStructure(AssignmentRefStructure):
    """
    Type for a reference to a TRAIN COMPONENT NUMBER ASSIGNMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TrainComponentLabelAssignmentRefStructure
    """

    name_of_ref_class: NameOfClassTrainComponentLabelAssignmentRefStructureType = field(
        default=NameOfClassTrainComponentLabelAssignmentRefStructureType.TRAIN_COMPONENT_LABEL_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
