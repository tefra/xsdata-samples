from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .stop_place import StopPlace

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StopPlacesInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of STOP PLACE.

    Attributes:
        stop_place: A STOP PLACE.
    """

    class Meta:
        name = "stopPlacesInFrame_RelStructure"

    stop_place: Sequence[StopPlace] = field(
        default_factory=list,
        metadata={
            "name": "StopPlace",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
