from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_type_enum_1 import ConditionTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class ConditionTypeEnum2:
    class Meta:
        name = "_ConditionTypeEnum"

    value: ConditionTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
