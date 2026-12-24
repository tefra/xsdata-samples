from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.enforcement_method_type_enum_1 import (
    EnforcementMethodTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class EnforcementMethodTypeEnum2:
    class Meta:
        name = "_EnforcementMethodTypeEnum"

    value: EnforcementMethodTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
