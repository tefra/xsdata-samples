from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.esporg_standard_level_enum_1 import (
    EsporgStandardLevelEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class EsporgStandardLevelEnum2:
    class Meta:
        name = "_EsporgStandardLevelEnum"

    value: EsporgStandardLevelEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
