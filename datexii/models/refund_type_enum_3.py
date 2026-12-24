from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.refund_type_enum_1 import RefundTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class RefundTypeEnum3:
    class Meta:
        name = "_RefundTypeEnum"

    value: RefundTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
