from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .start_time_at_stop_point import StartTimeAtStopPoint
from .start_time_at_stop_point_ref import StartTimeAtStopPointRef
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StartTimeAtStopPointsRelStructure(StrictContainmentAggregationStructure):
    """
    Type for a list of START TIME AT STOP POINT.
    """

    class Meta:
        name = "startTimeAtStopPoints_RelStructure"

    start_time_at_stop_point_ref_or_start_time_at_stop_point: Sequence[
        StartTimeAtStopPointRef | StartTimeAtStopPoint
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "StartTimeAtStopPointRef",
                    "type": StartTimeAtStopPointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "StartTimeAtStopPoint",
                    "type": StartTimeAtStopPoint,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
