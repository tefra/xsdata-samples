from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.traffic_trend_type_enum_1 import TrafficTrendTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class TrafficTrendTypeEnum2:
    class Meta:
        name = "_TrafficTrendTypeEnum"

    value: TrafficTrendTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
