from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.day_week_month import DayWeekMonth
from datexii.models.extension_type import ExtensionType
from datexii.models.instance_of_day_enum_2 import InstanceOfDayEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class InstanceOfDayWithinMonth(DayWeekMonth):
    applicable_instance_of_day_within_month: list[InstanceOfDayEnum2] = field(
        default_factory=list,
        metadata={
            "name": "applicableInstanceOfDayWithinMonth",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "min_occurs": 1,
            "max_occurs": 5,
        },
    )
    instance_of_day_within_month_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_instanceOfDayWithinMonthExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
