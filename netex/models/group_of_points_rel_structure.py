from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .group_of_points import GroupOfPoints
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfPointsRelStructure(StrictContainmentAggregationStructure):
    """
    Type for a list of GROUPs OF POINTs.
    """

    class Meta:
        name = "groupOfPoints_RelStructure"

    group_of_points: Sequence[GroupOfPoints] = field(
        default_factory=list,
        metadata={
            "name": "GroupOfPoints",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
