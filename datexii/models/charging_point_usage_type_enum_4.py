from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.charging_point_usage_type_enum_2 import (
    ChargingPointUsageTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class ChargingPointUsageTypeEnum4:
    class Meta:
        name = "_ChargingPointUsageTypeEnum"

    value: ChargingPointUsageTypeEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
