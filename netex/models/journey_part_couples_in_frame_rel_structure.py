from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .journey_part_couple import JourneyPartCouple

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyPartCouplesInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of JOURNEY PART COUPLEs.
    """

    class Meta:
        name = "journeyPartCouplesInFrame_RelStructure"

    journey_part_couple: Sequence[JourneyPartCouple] = field(
        default_factory=list,
        metadata={
            "name": "JourneyPartCouple",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
