from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.traffic_flow_characteristics_enum_1 import (
    TrafficFlowCharacteristicsEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class TrafficFlowCharacteristicsEnum2:
    class Meta:
        name = "_TrafficFlowCharacteristicsEnum"

    value: TrafficFlowCharacteristicsEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
