from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_train_component_stop_assignment_ref_structure_type import (
    NameOfClassTrainComponentStopAssignmentRefStructureType,
)
from .passenger_boarding_position_assignment_ref_structure import (
    PassengerBoardingPositionAssignmentRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainComponentStopAssignmentRefStructure(
    PassengerBoardingPositionAssignmentRefStructure
):
    """
    Type for a reference to a TRAIN COMPONENT STOP ASSIGNMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TrainComponentStopAssignmentRefStructure
    """

    name_of_ref_class: NameOfClassTrainComponentStopAssignmentRefStructureType = field(
        default=NameOfClassTrainComponentStopAssignmentRefStructureType.TRAIN_COMPONENT_STOP_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
