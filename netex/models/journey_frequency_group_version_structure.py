from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import ForwardRef

from xsdata.models.datatype import XmlTime

from .explicit_journey_refs_rel_structure import (
    ExplicitJourneyRefsRelStructure,
)
from .group_of_entities_version_structure import (
    GroupOfEntitiesVersionStructure,
)
from .time_demand_type_refs_rel_structure import TimeDemandTypeRefsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyFrequencyGroupVersionStructure(GroupOfEntitiesVersionStructure):
    """
    Type for JOURNEY FREQUENCY GROUP.

    Attributes:
        choice:
        time_demand_types: TIME DEMAND TYPES associated with JOURNEY
            FREQUENCY GROUP.
        journeys: TIME DEMAND TYPES associated with JOURNEY FREQUENCY
            GROUP.
    """

    class Meta:
        name = "JourneyFrequencyGroup_VersionStructure"

    choice: Sequence[
        JourneyFrequencyGroupVersionStructure.FirstDepartureTime
        | JourneyFrequencyGroupVersionStructure.FirstDayOffset
        | JourneyFrequencyGroupVersionStructure.LastDepartureTime
        | JourneyFrequencyGroupVersionStructure.LastDayOffset
        | JourneyFrequencyGroupVersionStructure.FirstArrivalTime
        | JourneyFrequencyGroupVersionStructure.LastArrivalTime
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FirstDepartureTime",
                    "type": ForwardRef(
                        "JourneyFrequencyGroupVersionStructure.FirstDepartureTime"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "FirstDayOffset",
                    "type": ForwardRef(
                        "JourneyFrequencyGroupVersionStructure.FirstDayOffset"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "LastDepartureTime",
                    "type": ForwardRef(
                        "JourneyFrequencyGroupVersionStructure.LastDepartureTime"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "LastDayOffset",
                    "type": ForwardRef(
                        "JourneyFrequencyGroupVersionStructure.LastDayOffset"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "FirstArrivalTime",
                    "type": ForwardRef(
                        "JourneyFrequencyGroupVersionStructure.FirstArrivalTime"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "LastArrivalTime",
                    "type": ForwardRef(
                        "JourneyFrequencyGroupVersionStructure.LastArrivalTime"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
            "max_occurs": 4,
        },
    )
    time_demand_types: TimeDemandTypeRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "timeDemandTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    journeys: ExplicitJourneyRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

    @dataclass(kw_only=True)
    class FirstDepartureTime:
        value: XmlTime = field()

    @dataclass(kw_only=True)
    class FirstDayOffset:
        value: int = field(default=0)

    @dataclass(kw_only=True)
    class LastDepartureTime:
        value: XmlTime = field()

    @dataclass(kw_only=True)
    class LastDayOffset:
        value: int = field(default=0)

    @dataclass(kw_only=True)
    class FirstArrivalTime:
        value: XmlTime = field()

    @dataclass(kw_only=True)
    class LastArrivalTime:
        value: XmlTime = field()
