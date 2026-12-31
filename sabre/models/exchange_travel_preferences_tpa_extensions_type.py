from __future__ import annotations

from dataclasses import dataclass, field

from sabre.models.tax_code_type import TaxCodeType
from sabre.models.travel_preferences_tpa_extensions_taxes_group_exempt_all_taxes import (
    TravelPreferencesTpaExtensionsTaxesGroupExemptAllTaxes,
)
from sabre.models.travel_preferences_tpa_extensions_taxes_group_exempt_all_taxes_and_fees import (
    TravelPreferencesTpaExtensionsTaxesGroupExemptAllTaxesAndFees,
)
from sabre.models.travel_preferences_tpa_extensions_taxes_group_taxes import (
    TravelPreferencesTpaExtensionsTaxesGroupTaxes,
)

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class ExchangeTravelPreferencesTpaExtensionsType:
    """
    Attributes:
        exempt_all_taxes: Exempt all taxes (/TE)
        exempt_all_taxes_and_fees: Exempt all taxes and fees (/TN)
        taxes: Specify Taxes (/TX)
        exempt_tax: Exempt Tax (/TE)
        settlement_method:
    """

    class Meta:
        name = "ExchangeTravelPreferencesTPA_ExtensionsType"

    exempt_all_taxes: (
        TravelPreferencesTpaExtensionsTaxesGroupExemptAllTaxes | None
    ) = field(
        default=None,
        metadata={
            "name": "ExemptAllTaxes",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    exempt_all_taxes_and_fees: (
        TravelPreferencesTpaExtensionsTaxesGroupExemptAllTaxesAndFees | None
    ) = field(
        default=None,
        metadata={
            "name": "ExemptAllTaxesAndFees",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    taxes: TravelPreferencesTpaExtensionsTaxesGroupTaxes | None = field(
        default=None,
        metadata={
            "name": "Taxes",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    exempt_tax: list[TaxCodeType] = field(
        default_factory=list,
        metadata={
            "name": "ExemptTax",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    settlement_method: str | None = field(
        default=None,
        metadata={
            "name": "SettlementMethod",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
            "pattern": r"^(?:[a-zA-Z0-9]{3})$",
        },
    )
