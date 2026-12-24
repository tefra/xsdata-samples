from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from datexii.models.energy_based_applicability import EnergyBasedApplicability
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.overall_period import OverallPeriod
from datexii.models.price_type_enum_2 import PriceTypeEnum2
from datexii.models.time_based_applicability import TimeBasedApplicability

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class EnergyPrice:
    price_group_index: int = field(
        metadata={
            "name": "priceGroupIndex",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        }
    )
    price_type: PriceTypeEnum2 = field(
        metadata={
            "name": "priceType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        }
    )
    value: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
            "total_digits": 8,
            "fraction_digits": 2,
        }
    )
    price_cap: Decimal | None = field(
        default=None,
        metadata={
            "name": "priceCap",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
            "total_digits": 8,
            "fraction_digits": 2,
        },
    )
    tax_included: bool | None = field(
        default=None,
        metadata={
            "name": "taxIncluded",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    tax_rate: float | None = field(
        default=None,
        metadata={
            "name": "taxRate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    additional_information: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "additionalInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    overall_period: OverallPeriod | None = field(
        default=None,
        metadata={
            "name": "overallPeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    time_based_applicability: TimeBasedApplicability | None = field(
        default=None,
        metadata={
            "name": "timeBasedApplicability",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    energy_based_applicability: EnergyBasedApplicability | None = field(
        default=None,
        metadata={
            "name": "energyBasedApplicability",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    energy_price_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_energyPriceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
