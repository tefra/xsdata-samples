from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.diesel_type_enum_1 import DieselTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class DieselTypeEnum2:
    class Meta:
        name = "_DieselTypeEnum"

    value: DieselTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
