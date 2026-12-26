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
    :ivar train_ref_or_train_in_compound_train_ref:
    :ivar train_element_ref_or_train_component_ref:
    :ivar entrance_to_vehicle_ref:
    :ivar formation_status_or_vehicle_in_formation_status:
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
    formation_status_or_vehicle_in_formation_status: (
        FormationStatusStructure | VehicleInFormationStatusStructure
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FormationStatus",
                    "type": FormationStatusStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "VehicleInFormationStatus",
                    "type": VehicleInFormationStatusStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        }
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
