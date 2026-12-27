from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from .artifact import Artifact
from .association import Association
from .boundary_event import BoundaryEvent
from .business_rule_task import BusinessRuleTask
from .call_activity import CallActivity
from .call_choreography import CallChoreography
from .choreography_task import ChoreographyTask
from .complex_gateway import ComplexGateway
from .data_object import DataObject
from .data_object_reference import DataObjectReference
from .data_store_reference import DataStoreReference
from .end_event import EndEvent
from .event import Event
from .event_based_gateway import EventBasedGateway
from .exclusive_gateway import ExclusiveGateway
from .flow_element import FlowElement
from .group import Group
from .implicit_throw_event import ImplicitThrowEvent
from .inclusive_gateway import InclusiveGateway
from .intermediate_catch_event import IntermediateCatchEvent
from .intermediate_throw_event import IntermediateThrowEvent
from .lane_set import LaneSet
from .manual_task import ManualTask
from .parallel_gateway import ParallelGateway
from .receive_task import ReceiveTask
from .script_task import ScriptTask
from .send_task import SendTask
from .sequence_flow import SequenceFlow
from .service_task import ServiceTask
from .start_event import StartEvent
from .t_activity import TActivity
from .t_ad_hoc_ordering import TAdHocOrdering
from .t_choreography_activity import TChoreographyActivity
from .t_expression import TExpression
from .t_transaction_method_value import TTransactionMethodValue
from .task import Task
from .text_annotation import TextAnnotation
from .user_task import UserTask

__NAMESPACE__ = "http://www.omg.org/spec/BPMN/20100524/MODEL"


@dataclass(kw_only=True)
class TSubChoreography(TChoreographyActivity):
    class Meta:
        name = "tSubChoreography"

    choice: list[
        UserTask
        | Transaction
        | Task
        | SubProcess
        | SubChoreography
        | StartEvent
        | ServiceTask
        | SequenceFlow
        | SendTask
        | ScriptTask
        | ReceiveTask
        | ParallelGateway
        | ManualTask
        | IntermediateThrowEvent
        | IntermediateCatchEvent
        | InclusiveGateway
        | ImplicitThrowEvent
        | ExclusiveGateway
        | EventBasedGateway
        | Event
        | EndEvent
        | DataStoreReference
        | DataObjectReference
        | DataObject
        | ComplexGateway
        | ChoreographyTask
        | CallChoreography
        | CallActivity
        | BusinessRuleTask
        | BoundaryEvent
        | AdHocSubProcess
        | FlowElement
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "userTask",
                    "type": UserTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "transaction",
                    "type": ForwardRef("Transaction"),
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "task",
                    "type": Task,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "subProcess",
                    "type": ForwardRef("SubProcess"),
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "subChoreography",
                    "type": ForwardRef("SubChoreography"),
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "startEvent",
                    "type": StartEvent,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "serviceTask",
                    "type": ServiceTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "sequenceFlow",
                    "type": SequenceFlow,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "sendTask",
                    "type": SendTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "scriptTask",
                    "type": ScriptTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "receiveTask",
                    "type": ReceiveTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "parallelGateway",
                    "type": ParallelGateway,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "manualTask",
                    "type": ManualTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "intermediateThrowEvent",
                    "type": IntermediateThrowEvent,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "intermediateCatchEvent",
                    "type": IntermediateCatchEvent,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "inclusiveGateway",
                    "type": InclusiveGateway,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "implicitThrowEvent",
                    "type": ImplicitThrowEvent,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "exclusiveGateway",
                    "type": ExclusiveGateway,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "eventBasedGateway",
                    "type": EventBasedGateway,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "event",
                    "type": Event,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "endEvent",
                    "type": EndEvent,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "dataStoreReference",
                    "type": DataStoreReference,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "dataObjectReference",
                    "type": DataObjectReference,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "dataObject",
                    "type": DataObject,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "complexGateway",
                    "type": ComplexGateway,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "choreographyTask",
                    "type": ChoreographyTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "callChoreography",
                    "type": CallChoreography,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "callActivity",
                    "type": CallActivity,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "businessRuleTask",
                    "type": BusinessRuleTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "boundaryEvent",
                    "type": BoundaryEvent,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "adHocSubProcess",
                    "type": ForwardRef("AdHocSubProcess"),
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "flowElement",
                    "type": FlowElement,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
            ),
        },
    )
    choice_1: list[TextAnnotation | Group | Association | Artifact] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "textAnnotation",
                    "type": TextAnnotation,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "group",
                    "type": Group,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "association",
                    "type": Association,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "artifact",
                    "type": Artifact,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class SubChoreography(TSubChoreography):
    class Meta:
        name = "subChoreography"
        namespace = "http://www.omg.org/spec/BPMN/20100524/MODEL"


@dataclass(kw_only=True)
class TSubProcess(TActivity):
    class Meta:
        name = "tSubProcess"

    lane_set: list[LaneSet] = field(
        default_factory=list,
        metadata={
            "name": "laneSet",
            "type": "Element",
            "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
        },
    )
    choice_1: list[
        UserTask
        | Transaction
        | Task
        | SubProcess
        | SubChoreography
        | StartEvent
        | ServiceTask
        | SequenceFlow
        | SendTask
        | ScriptTask
        | ReceiveTask
        | ParallelGateway
        | ManualTask
        | IntermediateThrowEvent
        | IntermediateCatchEvent
        | InclusiveGateway
        | ImplicitThrowEvent
        | ExclusiveGateway
        | EventBasedGateway
        | Event
        | EndEvent
        | DataStoreReference
        | DataObjectReference
        | DataObject
        | ComplexGateway
        | ChoreographyTask
        | CallChoreography
        | CallActivity
        | BusinessRuleTask
        | BoundaryEvent
        | AdHocSubProcess
        | FlowElement
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "userTask",
                    "type": UserTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "transaction",
                    "type": ForwardRef("Transaction"),
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "task",
                    "type": Task,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "subProcess",
                    "type": ForwardRef("SubProcess"),
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "subChoreography",
                    "type": SubChoreography,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "startEvent",
                    "type": StartEvent,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "serviceTask",
                    "type": ServiceTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "sequenceFlow",
                    "type": SequenceFlow,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "sendTask",
                    "type": SendTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "scriptTask",
                    "type": ScriptTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "receiveTask",
                    "type": ReceiveTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "parallelGateway",
                    "type": ParallelGateway,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "manualTask",
                    "type": ManualTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "intermediateThrowEvent",
                    "type": IntermediateThrowEvent,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "intermediateCatchEvent",
                    "type": IntermediateCatchEvent,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "inclusiveGateway",
                    "type": InclusiveGateway,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "implicitThrowEvent",
                    "type": ImplicitThrowEvent,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "exclusiveGateway",
                    "type": ExclusiveGateway,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "eventBasedGateway",
                    "type": EventBasedGateway,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "event",
                    "type": Event,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "endEvent",
                    "type": EndEvent,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "dataStoreReference",
                    "type": DataStoreReference,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "dataObjectReference",
                    "type": DataObjectReference,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "dataObject",
                    "type": DataObject,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "complexGateway",
                    "type": ComplexGateway,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "choreographyTask",
                    "type": ChoreographyTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "callChoreography",
                    "type": CallChoreography,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "callActivity",
                    "type": CallActivity,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "businessRuleTask",
                    "type": BusinessRuleTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "boundaryEvent",
                    "type": BoundaryEvent,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "adHocSubProcess",
                    "type": ForwardRef("AdHocSubProcess"),
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "flowElement",
                    "type": FlowElement,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
            ),
        },
    )
    choice_2: list[TextAnnotation | Group | Association | Artifact] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "textAnnotation",
                    "type": TextAnnotation,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "group",
                    "type": Group,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "association",
                    "type": Association,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "artifact",
                    "type": Artifact,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
            ),
        },
    )
    triggered_by_event: bool = field(
        default=False,
        metadata={
            "name": "triggeredByEvent",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class SubProcess(TSubProcess):
    class Meta:
        name = "subProcess"
        namespace = "http://www.omg.org/spec/BPMN/20100524/MODEL"


@dataclass(kw_only=True)
class TAdHocSubProcess(TSubProcess):
    class Meta:
        name = "tAdHocSubProcess"

    completion_condition: TExpression | None = field(
        default=None,
        metadata={
            "name": "completionCondition",
            "type": "Element",
            "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
        },
    )
    cancel_remaining_instances: bool = field(
        default=True,
        metadata={
            "name": "cancelRemainingInstances",
            "type": "Attribute",
        },
    )
    ordering: TAdHocOrdering | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class TTransaction(TSubProcess):
    class Meta:
        name = "tTransaction"

    method: str | TTransactionMethodValue = field(
        default=TTransactionMethodValue.COMPENSATE,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class AdHocSubProcess(TAdHocSubProcess):
    class Meta:
        name = "adHocSubProcess"
        namespace = "http://www.omg.org/spec/BPMN/20100524/MODEL"


@dataclass(kw_only=True)
class Transaction(TTransaction):
    class Meta:
        name = "transaction"
        namespace = "http://www.omg.org/spec/BPMN/20100524/MODEL"
