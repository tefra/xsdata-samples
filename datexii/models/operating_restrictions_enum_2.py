from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.operating_restrictions_enum_1 import (
    OperatingRestrictionsEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class OperatingRestrictionsEnum2:
    class Meta:
        name = "_OperatingRestrictionsEnum"

    value: OperatingRestrictionsEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
