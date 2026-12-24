from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.charging_point_usage_type_enum_1 import (
    ChargingPointUsageTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class ChargingPointUsageTypeEnum3:
    class Meta:
        name = "_ChargingPointUsageTypeEnum"

    value: ChargingPointUsageTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
