from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.nuts_code_type_enum_1 import NutsCodeTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class NutsCodeTypeEnum2:
    class Meta:
        name = "_NutsCodeTypeEnum"

    value: NutsCodeTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
