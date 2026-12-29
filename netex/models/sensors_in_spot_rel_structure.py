from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .sensor_in_spot import SensorInSpot
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SensorsInSpotRelStructure(StrictContainmentAggregationStructure):
    """
    Type for a list of SENSORs in SPOT.
    """

    class Meta:
        name = "sensorsInSpot_RelStructure"

    sensor_in_spot: Sequence[SensorInSpot] = field(
        default_factory=list,
        metadata={
            "name": "SensorInSpot",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
