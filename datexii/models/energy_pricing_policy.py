from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.pricing_policy_enum_2 import PricingPolicyEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class EnergyPricingPolicy:
    pricing_policy: list[PricingPolicyEnum2] = field(
        default_factory=list,
        metadata={
            "name": "pricingPolicy",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    combination_with_parking_fee: bool | None = field(
        default=None,
        metadata={
            "name": "combinationWithParkingFee",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    discount: float | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    maximum_delivery_fee: Decimal | None = field(
        default=None,
        metadata={
            "name": "maximumDeliveryFee",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
            "total_digits": 8,
            "fraction_digits": 2,
        },
    )
    minimum_delivery_fee: Decimal | None = field(
        default=None,
        metadata={
            "name": "minimumDeliveryFee",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
            "total_digits": 8,
            "fraction_digits": 2,
        },
    )
    additional_information: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "additionalInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    energy_pricing_policy_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_energyPricingPolicyExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
