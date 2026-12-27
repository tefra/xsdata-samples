from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from .t_event_definition import TEventDefinition
from .t_expression import TExpression

__NAMESPACE__ = "http://www.omg.org/spec/BPMN/20100524/MODEL"


@dataclass(kw_only=True)
class TTimerEventDefinition(TEventDefinition):
    class Meta:
        name = "tTimerEventDefinition"

    time_date_or_time_duration_or_time_cycle: (
        TTimerEventDefinition.TimeDate
        | TTimerEventDefinition.TimeDuration
        | TTimerEventDefinition.TimeCycle
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "timeDate",
                    "type": ForwardRef("TTimerEventDefinition.TimeDate"),
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "timeDuration",
                    "type": ForwardRef("TTimerEventDefinition.TimeDuration"),
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "timeCycle",
                    "type": ForwardRef("TTimerEventDefinition.TimeCycle"),
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class TimeDate(TExpression):
        pass

    @dataclass(kw_only=True)
    class TimeDuration(TExpression):
        pass

    @dataclass(kw_only=True)
    class TimeCycle(TExpression):
        pass
