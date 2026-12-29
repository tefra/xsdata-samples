from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_train_stop_assignment_ref_structure_type import (
    NameOfClassTrainStopAssignmentRefStructureType,
)
from .stop_assignment_ref_structure import StopAssignmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainStopAssignmentRefStructure(StopAssignmentRefStructure):
    """
    DEPRECATED - Use PASSENGER BOARDING POSITION ASSIGNMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TrainStopAssignmentRefStructure
    """

    name_of_ref_class: NameOfClassTrainStopAssignmentRefStructureType = field(
        default=NameOfClassTrainStopAssignmentRefStructureType.TRAIN_STOP_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
