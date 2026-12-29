from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .journey_layover import JourneyLayover
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyLayoversRelStructure(StrictContainmentAggregationStructure):
    """
    Type for a list of JOURNEY LAYOVERs.
    """

    class Meta:
        name = "journeyLayovers_RelStructure"

    journey_layover: Sequence[JourneyLayover] = field(
        default_factory=list,
        metadata={
            "name": "JourneyLayover",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
