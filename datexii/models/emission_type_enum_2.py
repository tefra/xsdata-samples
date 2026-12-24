from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.emission_type_enum_1 import EmissionTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class EmissionTypeEnum2:
    class Meta:
        name = "_EmissionTypeEnum"

    value: EmissionTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
