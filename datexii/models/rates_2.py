from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.overall_period import OverallPeriod
from datexii.models.payment import Payment

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class Rates2:
    class Meta:
        name = "Rates"

    applicable_currency: list[str] = field(
        default_factory=list,
        metadata={
            "name": "applicableCurrency",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "max_length": 1024,
            "pattern": r"^(?:[A-Z][A-Z][A-Z])$",
        },
    )
    payment: Payment | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    overall_period: OverallPeriod | None = field(
        default=None,
        metadata={
            "name": "overallPeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    rates_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_ratesExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
