from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .journey_meeting import JourneyMeeting

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyMeetingsInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of JOURNEY MEETINGs.
    """

    class Meta:
        name = "journeyMeetingsInFrame_RelStructure"

    journey_meeting: Sequence[JourneyMeeting] = field(
        default_factory=list,
        metadata={
            "name": "JourneyMeeting",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
