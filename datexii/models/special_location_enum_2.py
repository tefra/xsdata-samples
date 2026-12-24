from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.special_location_enum_1 import SpecialLocationEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class SpecialLocationEnum2:
    class Meta:
        name = "_SpecialLocationEnum"

    value: SpecialLocationEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
