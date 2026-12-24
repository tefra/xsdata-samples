from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.rates_2 import Rates2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class UnknownRates2(Rates2):
    class Meta:
        name = "UnknownRates"

    unknown_rates_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_unknownRatesExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
