from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.staff_enum_1 import StaffEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class StaffEnum2:
    class Meta:
        name = "_StaffEnum"

    value: StaffEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
