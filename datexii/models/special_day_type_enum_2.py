from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.special_day_type_enum_1 import SpecialDayTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class SpecialDayTypeEnum2:
    class Meta:
        name = "_SpecialDayTypeEnum"

    value: SpecialDayTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
