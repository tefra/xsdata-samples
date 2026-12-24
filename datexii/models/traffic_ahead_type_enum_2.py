from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.traffic_ahead_type_enum_1 import TrafficAheadTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class TrafficAheadTypeEnum2:
    class Meta:
        name = "_TrafficAheadTypeEnum"

    value: TrafficAheadTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
