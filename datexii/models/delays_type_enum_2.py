from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.delays_type_enum_1 import DelaysTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class DelaysTypeEnum2:
    class Meta:
        name = "_DelaysTypeEnum"

    value: DelaysTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
