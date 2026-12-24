from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.surcharge_type_enum_1 import SurchargeTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class SurchargeTypeEnum3:
    class Meta:
        name = "_SurchargeTypeEnum"

    value: SurchargeTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
