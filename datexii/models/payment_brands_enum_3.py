from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.payment_brands_enum_1 import PaymentBrandsEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class PaymentBrandsEnum3:
    class Meta:
        name = "_PaymentBrandsEnum"

    value: PaymentBrandsEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
