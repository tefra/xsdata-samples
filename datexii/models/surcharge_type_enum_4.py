from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.surcharge_type_enum_2 import SurchargeTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class SurchargeTypeEnum4:
    class Meta:
        name = "_SurchargeTypeEnum"

    value: SurchargeTypeEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
