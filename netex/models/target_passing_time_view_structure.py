from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import ForwardRef

from xsdata.models.datatype import XmlDuration, XmlTime

from .headway_interval_structure import HeadwayIntervalStructure
from .passing_time_view_structure import PassingTimeViewStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TargetPassingTimeViewStructure(PassingTimeViewStructure):
    """
    Type for Simplified TARGET PASSING TIME.

    Attributes:
        choice:
        aimed_headway: Aimed Frequency of service.
    """

    class Meta:
        name = "TargetPassingTime_ViewStructure"

    choice: Sequence[
        TargetPassingTimeViewStructure.AimedArrivalTime
        | TargetPassingTimeViewStructure.ArrivalDayOffset
        | TargetPassingTimeViewStructure.AimedDepartureTime
        | TargetPassingTimeViewStructure.DepartureDayOffset
        | XmlDuration
        | TargetPassingTimeViewStructure.AimedNonstopPassingTime
        | TargetPassingTimeViewStructure.PassingTimeDayOffset
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AimedArrivalTime",
                    "type": ForwardRef(
                        "TargetPassingTimeViewStructure.AimedArrivalTime"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ArrivalDayOffset",
                    "type": ForwardRef(
                        "TargetPassingTimeViewStructure.ArrivalDayOffset"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "AimedDepartureTime",
                    "type": ForwardRef(
                        "TargetPassingTimeViewStructure.AimedDepartureTime"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DepartureDayOffset",
                    "type": ForwardRef(
                        "TargetPassingTimeViewStructure.DepartureDayOffset"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "AimedWaitingTime",
                    "type": XmlDuration,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "AimedNonstopPassingTime",
                    "type": ForwardRef(
                        "TargetPassingTimeViewStructure.AimedNonstopPassingTime"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PassingTimeDayOffset",
                    "type": ForwardRef(
                        "TargetPassingTimeViewStructure.PassingTimeDayOffset"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "max_occurs": 5,
        },
    )
    aimed_headway: HeadwayIntervalStructure | None = field(
        default=None,
        metadata={
            "name": "AimedHeadway",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

    @dataclass(kw_only=True)
    class AimedArrivalTime:
        value: XmlTime = field()

    @dataclass(kw_only=True)
    class ArrivalDayOffset:
        value: int = field()

    @dataclass(kw_only=True)
    class AimedDepartureTime:
        value: XmlTime = field()

    @dataclass(kw_only=True)
    class DepartureDayOffset:
        value: int = field()

    @dataclass(kw_only=True)
    class AimedNonstopPassingTime:
        value: XmlTime = field()

    @dataclass(kw_only=True)
    class PassingTimeDayOffset:
        value: int = field()
