from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.amount_in_currency_2 import AmountInCurrency2
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class RateDiscount2:
    class Meta:
        name = "RateDiscount"

    discount_rate: float | None = field(
        default=None,
        metadata={
            "name": "discountRate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    fixed_value: AmountInCurrency2 | None = field(
        default=None,
        metadata={
            "name": "fixedValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    rate_discount_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_rateDiscountExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
