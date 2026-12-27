from __future__ import annotations

from dataclasses import dataclass, field
from xml.etree.ElementTree import QName

from .cancel_event_definition import CancelEventDefinition
from .compensate_event_definition import CompensateEventDefinition
from .conditional_event_definition import ConditionalEventDefinition
from .data_input import DataInput
from .data_input_association import DataInputAssociation
from .error_event_definition import ErrorEventDefinition
from .escalation_event_definition import EscalationEventDefinition
from .event_definition import EventDefinition
from .input_set import InputSet
from .link_event_definition import LinkEventDefinition
from .message_event_definition import MessageEventDefinition
from .signal_event_definition import SignalEventDefinition
from .t_event import TEvent
from .terminate_event_definition import TerminateEventDefinition
from .timer_event_definition import TimerEventDefinition

__NAMESPACE__ = "http://www.omg.org/spec/BPMN/20100524/MODEL"


@dataclass(kw_only=True)
class TThrowEvent(TEvent):
    class Meta:
        name = "tThrowEvent"

    data_input: list[DataInput] = field(
        default_factory=list,
        metadata={
            "name": "dataInput",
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
    input_set: InputSet | None = field(
        default=None,
        metadata={
            "name": "inputSet",
            "type": "Element",
            "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
        },
    )
    choice: list[
        TimerEventDefinition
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
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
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
            ),
        },
    )
    event_definition_ref: list[QName] = field(
        default_factory=list,
        metadata={
            "name": "eventDefinitionRef",
            "type": "Element",
            "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
        },
    )
