from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .routing_constraint_zone import RoutingConstraintZone

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RoutingConstraintZonesInFrameRelStructure(
    ContainmentAggregationStructure
):
    """
    Type for containment in frame of ROUTING CONSTRAINT ZONE.
    """

    class Meta:
        name = "routingConstraintZonesInFrame_RelStructure"

    routing_constraint_zone: Sequence[RoutingConstraintZone] = field(
        default_factory=list,
        metadata={
            "name": "RoutingConstraintZone",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
