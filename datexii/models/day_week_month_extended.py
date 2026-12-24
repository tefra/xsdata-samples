from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.applicable_days_within_month_enum_2 import (
    ApplicableDaysWithinMonthEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class DayWeekMonthExtended:
    applicable_days_within_month: ApplicableDaysWithinMonthEnum2 = field(
        metadata={
            "name": "applicableDaysWithinMonth",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        }
    )
