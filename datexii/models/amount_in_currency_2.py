from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class AmountInCurrency2:
    class Meta:
        name = "AmountInCurrency"

    currency_value: Decimal = field(
        metadata={
            "name": "currencyValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "total_digits": 8,
            "fraction_digits": 2,
        }
    )
    currency_type: str = field(
        metadata={
            "name": "currencyType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "max_length": 1024,
            "pattern": r"^(?:[A-Z][A-Z][A-Z])$",
        }
    )
    amount_in_currency_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_amountInCurrencyExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
