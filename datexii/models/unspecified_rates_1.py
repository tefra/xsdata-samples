from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.rates_1 import Rates1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class UnspecifiedRates1(Rates1):
    class Meta:
        name = "UnspecifiedRates"

    unspecified_rates_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_unspecifiedRatesExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
