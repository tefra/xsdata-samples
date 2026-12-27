from __future__ import annotations

from dataclasses import dataclass, field
from xml.etree.ElementTree import QName

from .cancel_event_definition import CancelEventDefinition
from .compensate_event_definition import CompensateEventDefinition
from .conditional_event_definition import ConditionalEventDefinition
from .data_output import DataOutput
from .data_output_association import DataOutputAssociation
from .error_event_definition import ErrorEventDefinition
from .escalation_event_definition import EscalationEventDefinition
from .event_definition import EventDefinition
from .link_event_definition import LinkEventDefinition
from .message_event_definition import MessageEventDefinition
from .output_set import OutputSet
from .signal_event_definition import SignalEventDefinition
from .t_event import TEvent
from .terminate_event_definition import TerminateEventDefinition
from .timer_event_definition import TimerEventDefinition

__NAMESPACE__ = "http://www.omg.org/spec/BPMN/20100524/MODEL"


@dataclass(kw_only=True)
class TCatchEvent(TEvent):
    class Meta:
        name = "tCatchEvent"

    data_output: list[DataOutput] = field(
        default_factory=list,
        metadata={
            "name": "dataOutput",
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
    output_set: OutputSet | None = field(
        default=None,
        metadata={
            "name": "outputSet",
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
    parallel_multiple: bool = field(
        default=False,
        metadata={
            "name": "parallelMultiple",
            "type": "Attribute",
        },
    )
