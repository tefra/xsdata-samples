from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.subdivision_type_enum_1 import SubdivisionTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class SubdivisionTypeEnum2:
    class Meta:
        name = "_SubdivisionTypeEnum"

    value: SubdivisionTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
