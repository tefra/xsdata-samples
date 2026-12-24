from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.applicable_days_within_month_enum_1 import (
    ApplicableDaysWithinMonthEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class ApplicableDaysWithinMonthEnum2:
    class Meta:
        name = "_ApplicableDaysWithinMonthEnum"

    value: ApplicableDaysWithinMonthEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
