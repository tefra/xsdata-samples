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
class TrafficHeadway(TrafficData):
    average_distance_headway: FloatingPointMetreDistanceValue | None = field(
        default=None,
        metadata={
            "name": "averageDistanceHeadway",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    average_time_headway: DurationValue3 | None = field(
        default=None,
        metadata={
            "name": "averageTimeHeadway",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    traffic_headway_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trafficHeadwayExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
