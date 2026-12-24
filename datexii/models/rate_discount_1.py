from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.amount_in_currency_1 import AmountInCurrency1
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class RateDiscount1:
    class Meta:
        name = "RateDiscount"

    discount_rate: float | None = field(
        default=None,
        metadata={
            "name": "discountRate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    fixed_value: AmountInCurrency1 | None = field(
        default=None,
        metadata={
            "name": "fixedValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    rate_discount_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_rateDiscountExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
