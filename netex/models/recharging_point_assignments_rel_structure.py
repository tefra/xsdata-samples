from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .recharging_point_assignment import RechargingPointAssignment

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingPointAssignmentsRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of RECHARGING POINT ASSIGNMENTs.

    Attributes:
        recharging_point_assignment: Can be a STOP PLACE, VEHICLE
            MEETING POINT, TAXI RANK.
    """

    class Meta:
        name = "rechargingPointAssignments_RelStructure"

    recharging_point_assignment: Sequence[RechargingPointAssignment] = field(
        default_factory=list,
        metadata={
            "name": "RechargingPointAssignment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
