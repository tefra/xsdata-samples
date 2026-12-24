from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.traffic_regulation_order_status_enum_1 import (
    TrafficRegulationOrderStatusEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class TrafficRegulationOrderStatusEnum2:
    class Meta:
        name = "_TrafficRegulationOrderStatusEnum"

    value: TrafficRegulationOrderStatusEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
