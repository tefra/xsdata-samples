from __future__ import annotations

from dataclasses import dataclass, field

from .compound_train_ref import CompoundTrainRef
from .entity_in_version_structure import VersionedChildStructure
from .multilingual_string import MultilingualString
from .powered_train import PoweredTrain
from .powered_train_ref import PoweredTrainRef
from .train import Train
from .train_element_type_dummy import TrainElementTypeDummy
from .train_ref import TrainRef
from .unpowered_train import UnpoweredTrain
from .unpowered_train_ref import UnpoweredTrainRef
from .vehicle_orientation_enumeration import VehicleOrientationEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainInCompoundTrainVersionedChildStructure(VersionedChildStructure):
    """
    Type for a TRAIN IN COMPOUND TRAIN.

    Attributes:
        description: Description of TRAIN IN COMPOUND TRAIN.
        compound_train_ref: Reference to a TRAIN ELEMENT.
        choice:
        label: Label for TRAIN IN COMPOUND TRAIN.
        operational_orientation: Orientation of the TRAIN IN COMPOUND
            TRAIN
        reversed_orientation: Whether the component order of the TRAIN
            IN COMPOUND TRAIN is reversed compared to the order in the
            TRAIN.
        order: Order of TRAIN IN COMPOUND TRAIN within TRAIN. -v2.0
    """

    class Meta:
        name = "TrainInCompoundTrain_VersionedChildStructure"

    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    compound_train_ref: CompoundTrainRef | None = field(
        default=None,
        metadata={
            "name": "CompoundTrainRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    choice: (
        UnpoweredTrainRef
        | PoweredTrainRef
        | TrainRef
        | UnpoweredTrain
        | PoweredTrain
        | Train
        | TrainElementTypeDummy
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "UnpoweredTrainRef",
                    "type": UnpoweredTrainRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PoweredTrainRef",
                    "type": PoweredTrainRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TrainRef",
                    "type": TrainRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "UnpoweredTrain",
                    "type": UnpoweredTrain,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PoweredTrain",
                    "type": PoweredTrain,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "Train",
                    "type": Train,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TrainElementType_Dummy",
                    "type": TrainElementTypeDummy,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        }
    )
    label: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Label",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    operational_orientation: VehicleOrientationEnumeration | None = field(
        default=None,
        metadata={
            "name": "OperationalOrientation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "forwards",
        },
    )
    reversed_orientation: bool | None = field(
        default=None,
        metadata={
            "name": "ReversedOrientation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
