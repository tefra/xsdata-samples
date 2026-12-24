from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.duration_value_3 import DurationValue3
from datexii.models.extension_type import ExtensionType
from datexii.models.floating_point_metre_distance_value import (
    FloatingPointMetreDistanceValue,
)
from datexii.models.traffic_data import TrafficData

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class TrafficGap(TrafficData):
    average_distance_gap: FloatingPointMetreDistanceValue | None = field(
        default=None,
        metadata={
            "name": "averageDistanceGap",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    average_time_gap: DurationValue3 | None = field(
        default=None,
        metadata={
            "name": "averageTimeGap",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    traffic_gap_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trafficGapExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
