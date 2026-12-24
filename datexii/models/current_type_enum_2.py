from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.current_type_enum_1 import CurrentTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class CurrentTypeEnum2:
    class Meta:
        name = "_CurrentTypeEnum"

    value: CurrentTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
