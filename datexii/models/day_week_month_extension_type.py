from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.day_week_month_extended import DayWeekMonthExtended

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class DayWeekMonthExtensionType:
    class Meta:
        name = "_DayWeekMonthExtensionType"

    day_week_month_extended: DayWeekMonthExtended | None = field(
        default=None,
        metadata={
            "name": "dayWeekMonthExtended",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )
