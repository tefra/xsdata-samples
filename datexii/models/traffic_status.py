from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.basic_data import BasicData
from datexii.models.extension_type import ExtensionType
from datexii.models.traffic_status_value import TrafficStatusValue
from datexii.models.traffic_trend_type_enum_2 import TrafficTrendTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class TrafficStatus(BasicData):
    traffic_trend_type: TrafficTrendTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "trafficTrendType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    traffic_status: TrafficStatusValue | None = field(
        default=None,
        metadata={
            "name": "trafficStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    traffic_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trafficStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
