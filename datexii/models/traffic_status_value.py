from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.data_value import DataValue
from datexii.models.extension_type import ExtensionType
from datexii.models.traffic_status_enum_2 import TrafficStatusEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class TrafficStatusValue(DataValue):
    traffic_status_value: TrafficStatusEnum2 = field(
        metadata={
            "name": "trafficStatusValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        }
    )
    traffic_status_value_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trafficStatusValueExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
