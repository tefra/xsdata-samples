from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.abnormal_traffic_type_enum_2 import (
    AbnormalTrafficTypeEnum2,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.relative_traffic_flow_enum_2 import (
    RelativeTrafficFlowEnum2,
)
from datexii.models.traffic_element import TrafficElement
from datexii.models.traffic_flow_characteristics_enum_2 import (
    TrafficFlowCharacteristicsEnum2,
)
from datexii.models.traffic_trend_type_enum_2 import TrafficTrendTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class AbnormalTraffic(TrafficElement):
    abnormal_traffic_type: AbnormalTrafficTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "abnormalTrafficType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    number_of_vehicles_waiting: int | None = field(
        default=None,
        metadata={
            "name": "numberOfVehiclesWaiting",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    queue_length: int | None = field(
        default=None,
        metadata={
            "name": "queueLength",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    relative_traffic_flow: RelativeTrafficFlowEnum2 | None = field(
        default=None,
        metadata={
            "name": "relativeTrafficFlow",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    traffic_flow_characteristics: TrafficFlowCharacteristicsEnum2 | None = (
        field(
            default=None,
            metadata={
                "name": "trafficFlowCharacteristics",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/situation",
            },
        )
    )
    traffic_trend_type: TrafficTrendTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "trafficTrendType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    abnormal_traffic_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_abnormalTrafficExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
