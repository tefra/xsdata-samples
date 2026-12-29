from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .sensor_in_entrance import SensorInEntrance
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SensorsInEntranceRelStructure(StrictContainmentAggregationStructure):
    """
    Type for a list of SENSORs in ENTRANCE.
    """

    class Meta:
        name = "sensorsInEntrance_RelStructure"

    sensor_in_entrance: Sequence[SensorInEntrance] = field(
        default_factory=list,
        metadata={
            "name": "SensorInEntrance",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
