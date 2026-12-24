from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_passenger_stop_assignment_ref_structure_type import (
    NameOfClassPassengerStopAssignmentRefStructureType,
)
from .stop_assignment_ref_structure import StopAssignmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerStopAssignmentRefStructure(StopAssignmentRefStructure):
    name_of_ref_class: NameOfClassPassengerStopAssignmentRefStructureType = field(
        default=NameOfClassPassengerStopAssignmentRefStructureType.PASSENGER_STOP_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
