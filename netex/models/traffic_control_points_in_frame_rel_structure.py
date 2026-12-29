from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .traffic_control_point import TrafficControlPoint

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrafficControlPointsInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of TRAFFIC CONTROL POINTs.
    """

    class Meta:
        name = "trafficControlPointsInFrame_RelStructure"

    traffic_control_point: Sequence[TrafficControlPoint] = field(
        default_factory=list,
        metadata={
            "name": "TrafficControlPoint",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
