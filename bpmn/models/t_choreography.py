from __future__ import annotations

from dataclasses import dataclass, field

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
from .implicit_throw_event import ImplicitThrowEvent
from .inclusive_gateway import InclusiveGateway
from .intermediate_catch_event import IntermediateCatchEvent
from .intermediate_throw_event import IntermediateThrowEvent
from .manual_task import ManualTask
from .parallel_gateway import ParallelGateway
from .receive_task import ReceiveTask
from .script_task import ScriptTask
from .send_task import SendTask
from .sequence_flow import SequenceFlow
from .service_task import ServiceTask
from .start_event import StartEvent
from .t_collaboration import TCollaboration
from .t_sub_choreography import (
    AdHocSubProcess,
    SubChoreography,
    SubProcess,
    Transaction,
)
from .task import Task
from .user_task import UserTask

__NAMESPACE__ = "http://www.omg.org/spec/BPMN/20100524/MODEL"


@dataclass(kw_only=True)
class TChoreography(TCollaboration):
    class Meta:
        name = "tChoreography"

    choice_2: list[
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
