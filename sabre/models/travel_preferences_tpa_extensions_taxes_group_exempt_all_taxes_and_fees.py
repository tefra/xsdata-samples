from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class TravelPreferencesTpaExtensionsTaxesGroupExemptAllTaxesAndFees:
    class Meta:
        global_type = False

    value: bool = field(
        metadata={
            "name": "Value",
            "type": "Attribute",
        }
    )
