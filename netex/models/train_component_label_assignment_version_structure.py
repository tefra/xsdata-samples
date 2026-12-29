from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_version_structure import AssignmentVersionStructure
from .dead_run_ref import DeadRunRef
from .multilingual_string import MultilingualString
from .train_component_ref import TrainComponentRef
from .vehicle_journey_ref import VehicleJourneyRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainComponentLabelAssignmentVersionStructure(
    AssignmentVersionStructure
):
    """
    Type for TRAIN COMPONENT NUMBER ASSIGNMENT.

    Attributes:
        label: Label to assign.
        vehicle_journey_ref:
        train_component_ref:
    """

    class Meta:
        name = "TrainComponentLabelAssignment_VersionStructure"

    label: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Label",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_journey_ref: DeadRunRef | VehicleJourneyRef | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "DeadRunRef",
                    "type": DeadRunRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleJourneyRef",
                    "type": VehicleJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    train_component_ref: TrainComponentRef = field(
        metadata={
            "name": "TrainComponentRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
