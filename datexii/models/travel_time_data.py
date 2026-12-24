from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.basic_data import BasicData
from datexii.models.duration_value_3 import DurationValue3
from datexii.models.extension_type import ExtensionType
from datexii.models.speed_value import SpeedValue
from datexii.models.travel_time_trend_type_enum_2 import (
    TravelTimeTrendTypeEnum2,
)
from datexii.models.travel_time_type_enum_2 import TravelTimeTypeEnum2
from datexii.models.vehicle_type_enum_2 import VehicleTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class TravelTimeData(BasicData):
    travel_time_trend_type: TravelTimeTrendTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "travelTimeTrendType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    travel_time_type: TravelTimeTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "travelTimeType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    vehicle_type: list[VehicleTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "vehicleType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    travel_time: DurationValue3 | None = field(
        default=None,
        metadata={
            "name": "travelTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    free_flow_travel_time: DurationValue3 | None = field(
        default=None,
        metadata={
            "name": "freeFlowTravelTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    normally_expected_travel_time: DurationValue3 | None = field(
        default=None,
        metadata={
            "name": "normallyExpectedTravelTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    travel_time_delay: DurationValue3 | None = field(
        default=None,
        metadata={
            "name": "travelTimeDelay",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    free_flow_speed: SpeedValue | None = field(
        default=None,
        metadata={
            "name": "freeFlowSpeed",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    travel_time_data_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_travelTimeDataExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
