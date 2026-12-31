from __future__ import annotations

from dataclasses import dataclass, field

from sabre.models.tax_code_amount_type import TaxCodeAmountType

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class TravelPreferencesTpaExtensionsTaxesGroupTaxes:
    """
    Attributes:
        tax: Specify tax amount and code.
    """

    class Meta:
        global_type = False

    tax: list[TaxCodeAmountType] = field(
        default_factory=list,
        metadata={
            "name": "Tax",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
