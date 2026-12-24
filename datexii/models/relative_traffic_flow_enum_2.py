from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.relative_traffic_flow_enum_1 import (
    RelativeTrafficFlowEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class RelativeTrafficFlowEnum2:
    class Meta:
        name = "_RelativeTrafficFlowEnum"

    value: RelativeTrafficFlowEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
