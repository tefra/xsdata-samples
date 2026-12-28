from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.energy_pricing_policy import EnergyPricingPolicy
from datexii.models.extension_type import ExtensionType
from datexii.models.overall_period import OverallPeriod
from datexii.models.payment_method import PaymentMethod

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class Rates1:
    class Meta:
        name = "Rates"

    applicable_currency: list[str] = field(
        default_factory=list,
        metadata={
            "name": "applicableCurrency",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "max_length": 1024,
            "pattern": r"^(?:[A-Z][A-Z][A-Z])$",
        },
    )
    payment_method: PaymentMethod | None = field(
        default=None,
        metadata={
            "name": "paymentMethod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    overall_period: OverallPeriod | None = field(
        default=None,
        metadata={
            "name": "overallPeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    energy_pricing_policy: EnergyPricingPolicy | None = field(
        default=None,
        metadata={
            "name": "energyPricingPolicy",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    rates_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_ratesExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
