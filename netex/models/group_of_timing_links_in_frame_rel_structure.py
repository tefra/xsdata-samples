from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .group_of_timing_links import GroupOfTimingLinks

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfTimingLinksInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of GROUP OF TIMING LINKs.
    """

    class Meta:
        name = "groupOfTimingLinksInFrame_RelStructure"

    group_of_timing_links: Sequence[GroupOfTimingLinks] = field(
        default_factory=list,
        metadata={
            "name": "GroupOfTimingLinks",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
