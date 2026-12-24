from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class RateLineTax2:
    class Meta:
        name = "RateLineTax"

    tax_value: Decimal | None = field(
        default=None,
        metadata={
            "name": "taxValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "total_digits": 8,
            "fraction_digits": 2,
        },
    )
    tax_rate: float | None = field(
        default=None,
        metadata={
            "name": "taxRate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    tax_included: bool = field(
        metadata={
            "name": "taxIncluded",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        }
    )
    trigger: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    label_for_display: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "labelForDisplay",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    rate_line_tax_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_rateLineTaxExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
