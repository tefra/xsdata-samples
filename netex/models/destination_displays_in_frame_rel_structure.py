from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .destination_display import DestinationDisplay

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DestinationDisplaysInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of DESTINATION DISPLAY.
    """

    class Meta:
        name = "destinationDisplaysInFrame_RelStructure"

    destination_display: Sequence[DestinationDisplay] = field(
        default_factory=list,
        metadata={
            "name": "DestinationDisplay",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
