from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.right_type_enum_2 import RightTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class RightTypeEnum4:
    class Meta:
        name = "_RightTypeEnum"

    value: RightTypeEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
