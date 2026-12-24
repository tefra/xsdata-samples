from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.payment_brands_enum_2 import PaymentBrandsEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class PaymentBrandsEnum4:
    class Meta:
        name = "_PaymentBrandsEnum"

    value: PaymentBrandsEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
