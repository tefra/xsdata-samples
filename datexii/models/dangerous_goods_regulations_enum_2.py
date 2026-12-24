from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.dangerous_goods_regulations_enum_1 import (
    DangerousGoodsRegulationsEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class DangerousGoodsRegulationsEnum2:
    class Meta:
        name = "_DangerousGoodsRegulationsEnum"

    value: DangerousGoodsRegulationsEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
