from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.rate_line_usage_conditions_type_enum_1 import (
    RateLineUsageConditionsTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class RateLineUsageConditionsTypeEnum2:
    class Meta:
        name = "_RateLineUsageConditionsTypeEnum"

    value: RateLineUsageConditionsTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
