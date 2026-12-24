from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.month_of_year_enum_1 import MonthOfYearEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class MonthOfYearEnum2:
    class Meta:
        name = "_MonthOfYearEnum"

    value: MonthOfYearEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
