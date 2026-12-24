from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.speed_percentile import SpeedPercentile
from datexii.models.speed_value import SpeedValue
from datexii.models.traffic_data import TrafficData

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class TrafficSpeed(TrafficData):
    average_vehicle_speed: SpeedValue | None = field(
        default=None,
        metadata={
            "name": "averageVehicleSpeed",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    speed_percentile: list[SpeedPercentile] = field(
        default_factory=list,
        metadata={
            "name": "speedPercentile",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    normally_expected_speed: SpeedValue | None = field(
        default=None,
        metadata={
            "name": "normallyExpectedSpeed",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    minimum_speed: SpeedValue | None = field(
        default=None,
        metadata={
            "name": "minimumSpeed",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    maximum_speed: SpeedValue | None = field(
        default=None,
        metadata={
            "name": "maximumSpeed",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    traffic_speed_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trafficSpeedExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
