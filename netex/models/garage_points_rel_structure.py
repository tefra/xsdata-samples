from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .garage_point import GaragePoint
from .garage_point_ref import GaragePointRef
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GaragePointsRelStructure(StrictContainmentAggregationStructure):
    """
    Type for a list of GARAGEs.
    """

    class Meta:
        name = "garagePoints_RelStructure"

    garage_point_ref_or_garage_point: Sequence[
        GaragePointRef | GaragePoint
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "GaragePointRef",
                    "type": GaragePointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "GaragePoint",
                    "type": GaragePoint,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
