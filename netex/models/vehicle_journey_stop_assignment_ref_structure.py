from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_journey_stop_assignment_ref_structure_type import (
    NameOfClassVehicleJourneyStopAssignmentRefStructureType,
)
from .passenger_stop_assignment_ref_structure import (
    PassengerStopAssignmentRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleJourneyStopAssignmentRefStructure(
    PassengerStopAssignmentRefStructure
):
    """
    Type for a reference to a VEHICLE JOURNEY STOP ASSIGNMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleJourneyStopAssignmentRefStructure
    """

    name_of_ref_class: NameOfClassVehicleJourneyStopAssignmentRefStructureType = field(
        default=NameOfClassVehicleJourneyStopAssignmentRefStructureType.VEHICLE_JOURNEY_STOP_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
