from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.instance_of_day_enum_1 import InstanceOfDayEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class InstanceOfDayEnum2:
    class Meta:
        name = "_InstanceOfDayEnum"

    value: InstanceOfDayEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
