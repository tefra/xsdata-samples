from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.compound_train_ref import CompoundTrainRef
from siri.models.entrance_to_vehicle_ref import EntranceToVehicleRef
from siri.models.extensions_1 import Extensions1
from siri.models.formation_status_structure import FormationStatusStructure
from siri.models.recommended_action_structure import RecommendedActionStructure
from siri.models.situation_ref import SituationRef
from siri.models.train_component_ref import TrainComponentRef
from siri.models.train_element_ref import TrainElementRef
from siri.models.train_in_compound_train_ref import TrainInCompoundTrainRef
from siri.models.train_ref import TrainRef
from siri.models.vehicle_in_formation_status_structure import (
    VehicleInFormationStatusStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FormationConditionStructure:
    """
    Type for FORMATION CONDITION. (since SIRI 2.1).

    :ivar compound_train_ref:
    :ivar train_ref:
    :ivar train_in_compound_train_ref:
    :ivar train_element_ref:
    :ivar train_component_ref:
    :ivar entrance_to_vehicle_ref:
    :ivar formation_status: Status of formation, e.g., whether it has
        changed compared to the plan, certain VEHICLEs or features are
        missing or extra VEHICLEs are added.
    :ivar vehicle_in_formation_status: Status of a VEHICLE within
        formation, e.g., whether a VEHICLE is open, booked or has
        defective doors.
    :ivar situation_ref:
    :ivar recommended_action: Information on recommendations for
        passengers on how to deal with the formation change.
    :ivar extensions:
    """

    compound_train_ref: CompoundTrainRef | None = field(
        default=None,
        metadata={
            "name": "CompoundTrainRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    train_ref: TrainRef | None = field(
        default=None,
        metadata={
            "name": "TrainRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    train_in_compound_train_ref: TrainInCompoundTrainRef | None = field(
        default=None,
        metadata={
            "name": "TrainInCompoundTrainRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    train_element_ref: TrainElementRef | None = field(
        default=None,
        metadata={
            "name": "TrainElementRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    train_component_ref: TrainComponentRef | None = field(
        default=None,
        metadata={
            "name": "TrainComponentRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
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
    formation_status: FormationStatusStructure | None = field(
        default=None,
        metadata={
            "name": "FormationStatus",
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
    situation_ref: SituationRef | None = field(
        default=None,
        metadata={
            "name": "SituationRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    recommended_action: RecommendedActionStructure | None = field(
        default=None,
        metadata={
            "name": "RecommendedAction",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
