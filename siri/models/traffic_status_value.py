from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.basic_data_value import BasicDataValue
from siri.models.extension_type import ExtensionType
from siri.models.traffic_status_enum import TrafficStatusEnum
from siri.models.traffic_trend_type_enum import TrafficTrendTypeEnum

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class TrafficStatusValue(BasicDataValue):
    traffic_status: TrafficStatusEnum | None = field(
        default=None,
        metadata={
            "name": "trafficStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    traffic_trend_type: TrafficTrendTypeEnum | None = field(
        default=None,
        metadata={
            "name": "trafficTrendType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    traffic_status_value_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "trafficStatusValueExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
