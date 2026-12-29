from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)
from .zone_in_series_versioned_child_structure import (
    ZoneInSeriesVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ZonesInSeriesRelStructure(StrictContainmentAggregationStructure):
    """
    Type for a list of ZONEs IN SERIES.

    Attributes:
        zone_in_series: An ordered sequence of ZONEs IN SEQUENCE
            constraining the permitted routing.
    """

    class Meta:
        name = "zonesInSeries_RelStructure"

    zone_in_series: Sequence[ZoneInSeriesVersionedChildStructure] = field(
        default_factory=list,
        metadata={
            "name": "ZoneInSeries",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
