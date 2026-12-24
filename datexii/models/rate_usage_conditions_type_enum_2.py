from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.rate_usage_conditions_type_enum_1 import (
    RateUsageConditionsTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class RateUsageConditionsTypeEnum2:
    class Meta:
        name = "_RateUsageConditionsTypeEnum"

    value: RateUsageConditionsTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
