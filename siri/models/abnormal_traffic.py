from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abnormal_traffic_type_enum import AbnormalTrafficTypeEnum
from siri.models.extension_type import ExtensionType
from siri.models.relative_traffic_flow_enum import RelativeTrafficFlowEnum
from siri.models.traffic_element import TrafficElement
from siri.models.traffic_flow_characteristics_enum import (
    TrafficFlowCharacteristicsEnum,
)
from siri.models.traffic_trend_type_enum import TrafficTrendTypeEnum

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class AbnormalTraffic(TrafficElement):
    abnormal_traffic_type: AbnormalTrafficTypeEnum | None = field(
        default=None,
        metadata={
            "name": "abnormalTrafficType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    number_of_vehicles_waiting: int | None = field(
        default=None,
        metadata={
            "name": "numberOfVehiclesWaiting",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    queue_length: int | None = field(
        default=None,
        metadata={
            "name": "queueLength",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    relative_traffic_flow: RelativeTrafficFlowEnum | None = field(
        default=None,
        metadata={
            "name": "relativeTrafficFlow",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    traffic_flow_characteristics: TrafficFlowCharacteristicsEnum | None = (
        field(
            default=None,
            metadata={
                "name": "trafficFlowCharacteristics",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            },
        )
    )
    traffic_trend_type: TrafficTrendTypeEnum | None = field(
        default=None,
        metadata={
            "name": "trafficTrendType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    abnormal_traffic_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "abnormalTrafficExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
