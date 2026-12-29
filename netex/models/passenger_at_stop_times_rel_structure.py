from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .passenger_at_stop_time import PassengerAtStopTime
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerAtStopTimesRelStructure(StrictContainmentAggregationStructure):
    """
    Type for a list of PASSENGER AT STOP TIME.
    """

    class Meta:
        name = "passengerAtStopTimes_RelStructure"

    passenger_at_stop_time: Sequence[PassengerAtStopTime] = field(
        default_factory=list,
        metadata={
            "name": "PassengerAtStopTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
