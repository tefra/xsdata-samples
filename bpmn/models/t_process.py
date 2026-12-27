from __future__ import annotations

from dataclasses import dataclass, field
from xml.etree.ElementTree import QName

from .artifact import Artifact
from .association import Association
from .auditing import Auditing
from .boundary_event import BoundaryEvent
from .business_rule_task import BusinessRuleTask
from .call_activity import CallActivity
from .call_choreography import CallChoreography
from .choreography_task import ChoreographyTask
from .complex_gateway import ComplexGateway
from .correlation_subscription import CorrelationSubscription
from .data_object import DataObject
from .data_object_reference import DataObjectReference
from .data_store_reference import DataStoreReference
from .end_event import EndEvent
from .event import Event
from .event_based_gateway import EventBasedGateway
from .exclusive_gateway import ExclusiveGateway
from .flow_element import FlowElement
from .group import Group
from .human_performer import HumanPerformer
from .implicit_throw_event import ImplicitThrowEvent
from .inclusive_gateway import InclusiveGateway
from .intermediate_catch_event import IntermediateCatchEvent
from .intermediate_throw_event import IntermediateThrowEvent
from .lane_set import LaneSet
from .manual_task import ManualTask
from .monitoring import Monitoring
from .parallel_gateway import ParallelGateway
from .performer import Performer
from .potential_owner import PotentialOwner
from .property import Property
from .receive_task import ReceiveTask
from .resource_role import ResourceRole
from .script_task import ScriptTask
from .send_task import SendTask
from .sequence_flow import SequenceFlow
from .service_task import ServiceTask
from .start_event import StartEvent
from .t_callable_element import TCallableElement
from .t_process_type import TProcessType
from .t_sub_choreography import (
    AdHocSubProcess,
    SubChoreography,
    SubProcess,
    Transaction,
)
from .task import Task
from .text_annotation import TextAnnotation
from .user_task import UserTask

__NAMESPACE__ = "http://www.omg.org/spec/BPMN/20100524/MODEL"


@dataclass(kw_only=True)
class TProcess(TCallableElement):
    class Meta:
        name = "tProcess"

    auditing: Auditing | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
        },
    )
    monitoring: Monitoring | None = field(
        default=None,
        metadata={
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
    lane_set: list[LaneSet] = field(
        default_factory=list,
        metadata={
            "name": "laneSet",
            "type": "Element",
            "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
        },
    )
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
                    "type": Transaction,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "task",
                    "type": Task,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "subProcess",
                    "type": SubProcess,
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
                    "type": AdHocSubProcess,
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
    choice_2: list[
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
    correlation_subscription: list[CorrelationSubscription] = field(
        default_factory=list,
        metadata={
            "name": "correlationSubscription",
            "type": "Element",
            "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
        },
    )
    supports: list[QName] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
        },
    )
    process_type: TProcessType = field(
        default=TProcessType.NONE,
        metadata={
            "name": "processType",
            "type": "Attribute",
        },
    )
    is_closed: bool = field(
        default=False,
        metadata={
            "name": "isClosed",
            "type": "Attribute",
        },
    )
    is_executable: bool | None = field(
        default=None,
        metadata={
            "name": "isExecutable",
            "type": "Attribute",
        },
    )
    definitional_collaboration_ref: QName | None = field(
        default=None,
        metadata={
            "name": "definitionalCollaborationRef",
            "type": "Attribute",
        },
    )
