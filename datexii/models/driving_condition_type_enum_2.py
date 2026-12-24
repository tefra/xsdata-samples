from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.driving_condition_type_enum_1 import (
    DrivingConditionTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class DrivingConditionTypeEnum2:
    class Meta:
        name = "_DrivingConditionTypeEnum"

    value: DrivingConditionTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
