from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.compound_train_ref import CompoundTrainRef
from siri.models.entrance_to_vehicle_ref import EntranceToVehicleRef
from siri.models.stop_assignment_structure import StopAssignmentStructure
from siri.models.train_component_ref import TrainComponentRef
from siri.models.train_element_ref import TrainElementRef
from siri.models.train_in_compound_train_ref import TrainInCompoundTrainRef
from siri.models.train_ref import TrainRef
from siri.models.vehicle_in_formation_status_structure import (
    VehicleInFormationStatusStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FormationAssignmentStructure:
    """
    Assignment of the arrival/departure of a VEHICLE within a formation,
    e.g. carriage in a TRAIN composition, to a physical QUAY or nested QUAY
    (i.e. platform or sector of a platform). (since SIRI 2.1).

    :ivar compound_train_ref:
    :ivar train_ref_or_train_in_compound_train_ref:
    :ivar train_element_ref_or_train_component_ref:
    :ivar entrance_to_vehicle_ref:
    :ivar vehicle_in_formation_status: Information about a change of a
        VEHICLE within the formation, e.g., whether a VEHICLE is open,
        booked or has defective doors.
    :ivar train_stop_assignment: References to the QUAY on which the
        particular VEHICLE, i.e., component of the formation, arrives or
        departs from. If a QUAY is divided into sub-QUAYs or sectors
        (with the help of STOP ASSIGNMENTs), and a TRAIN COMPONENT spans
        over multiple sectors of the QUAY, the FORMATION ASSIGNMENT must
        reference all of them (in multiple STOP ASSIGNMENTs).
    """

    compound_train_ref: CompoundTrainRef | None = field(
        default=None,
        metadata={
            "name": "CompoundTrainRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    train_ref_or_train_in_compound_train_ref: (
        TrainRef | TrainInCompoundTrainRef | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TrainRef",
                    "type": TrainRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "TrainInCompoundTrainRef",
                    "type": TrainInCompoundTrainRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
    train_element_ref_or_train_component_ref: (
        TrainElementRef | TrainComponentRef | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TrainElementRef",
                    "type": TrainElementRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "TrainComponentRef",
                    "type": TrainComponentRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
    entrance_to_vehicle_ref: EntranceToVehicleRef | None = field(
        default=None,
        metadata={
            "name": "EntranceToVehicleRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_in_formation_status: VehicleInFormationStatusStructure | None = (
        field(
            default=None,
            metadata={
                "name": "VehicleInFormationStatus",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    train_stop_assignment: list[StopAssignmentStructure] = field(
        default_factory=list,
        metadata={
            "name": "TrainStopAssignment",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
