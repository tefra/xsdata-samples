from __future__ import annotations

from dataclasses import dataclass, field

from .bpmndiagram import Bpmndiagram
from .cancel_event_definition import CancelEventDefinition
from .category import Category
from .choreography import Choreography
from .collaboration import Collaboration
from .compensate_event_definition import CompensateEventDefinition
from .conditional_event_definition import ConditionalEventDefinition
from .correlation_property import CorrelationProperty
from .data_store import DataStore
from .end_point import EndPoint
from .error import Error
from .error_event_definition import ErrorEventDefinition
from .escalation import Escalation
from .escalation_event_definition import EscalationEventDefinition
from .event_definition import EventDefinition
from .extension import Extension
from .global_business_rule_task import GlobalBusinessRuleTask
from .global_choreography_task import GlobalChoreographyTask
from .global_conversation import GlobalConversation
from .global_manual_task import GlobalManualTask
from .global_script_task import GlobalScriptTask
from .global_task import GlobalTask
from .global_user_task import GlobalUserTask
from .import_mod import Import
from .interface import Interface
from .item_definition import ItemDefinition
from .link_event_definition import LinkEventDefinition
from .message import Message
from .message_event_definition import MessageEventDefinition
from .partner_entity import PartnerEntity
from .partner_role import PartnerRole
from .process import Process
from .relationship import Relationship
from .resource import Resource
from .root_element import RootElement
from .signal import Signal
from .signal_event_definition import SignalEventDefinition
from .terminate_event_definition import TerminateEventDefinition
from .timer_event_definition import TimerEventDefinition

__NAMESPACE__ = "http://www.omg.org/spec/BPMN/20100524/MODEL"


@dataclass(kw_only=True)
class TDefinitions:
    class Meta:
        name = "tDefinitions"

    import_value: list[Import] = field(
        default_factory=list,
        metadata={
            "name": "import",
            "type": "Element",
            "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
        },
    )
    extension: list[Extension] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
        },
    )
    choice: list[
        Signal
        | Resource
        | Process
        | PartnerRole
        | PartnerEntity
        | Message
        | ItemDefinition
        | Interface
        | GlobalUserTask
        | GlobalTask
        | GlobalScriptTask
        | GlobalManualTask
        | GlobalBusinessRuleTask
        | TimerEventDefinition
        | TerminateEventDefinition
        | SignalEventDefinition
        | MessageEventDefinition
        | LinkEventDefinition
        | EscalationEventDefinition
        | ErrorEventDefinition
        | ConditionalEventDefinition
        | CompensateEventDefinition
        | CancelEventDefinition
        | EventDefinition
        | Escalation
        | Error
        | EndPoint
        | DataStore
        | CorrelationProperty
        | GlobalConversation
        | GlobalChoreographyTask
        | Choreography
        | Collaboration
        | Category
        | RootElement
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "signal",
                    "type": Signal,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "resource",
                    "type": Resource,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "process",
                    "type": Process,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "partnerRole",
                    "type": PartnerRole,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "partnerEntity",
                    "type": PartnerEntity,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "message",
                    "type": Message,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "itemDefinition",
                    "type": ItemDefinition,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "interface",
                    "type": Interface,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "globalUserTask",
                    "type": GlobalUserTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "globalTask",
                    "type": GlobalTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "globalScriptTask",
                    "type": GlobalScriptTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "globalManualTask",
                    "type": GlobalManualTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "globalBusinessRuleTask",
                    "type": GlobalBusinessRuleTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "timerEventDefinition",
                    "type": TimerEventDefinition,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "terminateEventDefinition",
                    "type": TerminateEventDefinition,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "signalEventDefinition",
                    "type": SignalEventDefinition,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "messageEventDefinition",
                    "type": MessageEventDefinition,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "linkEventDefinition",
                    "type": LinkEventDefinition,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "escalationEventDefinition",
                    "type": EscalationEventDefinition,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "errorEventDefinition",
                    "type": ErrorEventDefinition,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "conditionalEventDefinition",
                    "type": ConditionalEventDefinition,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "compensateEventDefinition",
                    "type": CompensateEventDefinition,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "cancelEventDefinition",
                    "type": CancelEventDefinition,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "eventDefinition",
                    "type": EventDefinition,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "escalation",
                    "type": Escalation,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "error",
                    "type": Error,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "endPoint",
                    "type": EndPoint,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "dataStore",
                    "type": DataStore,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "correlationProperty",
                    "type": CorrelationProperty,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "globalConversation",
                    "type": GlobalConversation,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "globalChoreographyTask",
                    "type": GlobalChoreographyTask,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "choreography",
                    "type": Choreography,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "collaboration",
                    "type": Collaboration,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "category",
                    "type": Category,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "rootElement",
                    "type": RootElement,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
            ),
        },
    )
    bpmndiagram: list[Bpmndiagram] = field(
        default_factory=list,
        metadata={
            "name": "BPMNDiagram",
            "type": "Element",
            "namespace": "http://www.omg.org/spec/BPMN/20100524/DI",
        },
    )
    relationship: list[Relationship] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    target_namespace: str = field(
        metadata={
            "name": "targetNamespace",
            "type": "Attribute",
        }
    )
    expression_language: str = field(
        default="http://www.w3.org/1999/XPath",
        metadata={
            "name": "expressionLanguage",
            "type": "Attribute",
        },
    )
    type_language: str = field(
        default="http://www.w3.org/2001/XMLSchema",
        metadata={
            "name": "typeLanguage",
            "type": "Attribute",
        },
    )
    exporter: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    exporter_version: str | None = field(
        default=None,
        metadata={
            "name": "exporterVersion",
            "type": "Attribute",
        },
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )
