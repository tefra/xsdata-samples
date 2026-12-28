from __future__ import annotations

from dataclasses import dataclass, field

from .data_input_association import DataInputAssociation
from .data_output_association import DataOutputAssociation
from .human_performer import HumanPerformer
from .io_specification import IoSpecification
from .loop_characteristics import LoopCharacteristics
from .multi_instance_loop_characteristics import (
    MultiInstanceLoopCharacteristics,
)
from .performer import Performer
from .potential_owner import PotentialOwner
from .property import Property
from .resource_role import ResourceRole
from .standard_loop_characteristics import StandardLoopCharacteristics
from .t_flow_node import TFlowNode

__NAMESPACE__ = "http://www.omg.org/spec/BPMN/20100524/MODEL"


@dataclass(kw_only=True)
class TActivity(TFlowNode):
    class Meta:
        name = "tActivity"

    io_specification: IoSpecification | None = field(
        default=None,
        metadata={
            "name": "ioSpecification",
            "type": "Element",
            "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
        },
    )
    property: list[Property] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
        },
    )
    data_input_association: list[DataInputAssociation] = field(
        default_factory=list,
        metadata={
            "name": "dataInputAssociation",
            "type": "Element",
            "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
        },
    )
    data_output_association: list[DataOutputAssociation] = field(
        default_factory=list,
        metadata={
            "name": "dataOutputAssociation",
            "type": "Element",
            "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
        },
    )
    choice: list[
        PotentialOwner | HumanPerformer | Performer | ResourceRole
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "potentialOwner",
                    "type": PotentialOwner,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "humanPerformer",
                    "type": HumanPerformer,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "performer",
                    "type": Performer,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "resourceRole",
                    "type": ResourceRole,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
            ),
        },
    )
    standard_loop_characteristics_or_multi_instance_loop_characteristics_or_loop_characteristics: (
        StandardLoopCharacteristics
        | MultiInstanceLoopCharacteristics
        | LoopCharacteristics
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "standardLoopCharacteristics",
                    "type": StandardLoopCharacteristics,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "multiInstanceLoopCharacteristics",
                    "type": MultiInstanceLoopCharacteristics,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "loopCharacteristics",
                    "type": LoopCharacteristics,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
            ),
        },
    )
    is_for_compensation: bool = field(
        default=False,
        metadata={
            "name": "isForCompensation",
            "type": "Attribute",
        },
    )
    start_quantity: int = field(
        default=1,
        metadata={
            "name": "startQuantity",
            "type": "Attribute",
        },
    )
    completion_quantity: int = field(
        default=1,
        metadata={
            "name": "completionQuantity",
            "type": "Attribute",
        },
    )
    default: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "idref": True,
        },
    )
