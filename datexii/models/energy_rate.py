from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from xsdata.models.datatype import XmlDateTime

from datexii.models.energy_price import EnergyPrice
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.overall_period import OverallPeriod
from datexii.models.payment import Payment
from datexii.models.rate_policy_enum_2 import RatePolicyEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class EnergyRate:
    rate_policy: RatePolicyEnum2 = field(
        metadata={
            "name": "ratePolicy",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        }
    )
    last_updated: XmlDateTime = field(
        metadata={
            "name": "lastUpdated",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        }
    )
    applicable_currency: list[str] = field(
        default_factory=list,
        metadata={
            "name": "applicableCurrency",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
            "min_occurs": 1,
            "max_length": 1024,
            "pattern": r"^(?:[A-Z][A-Z][A-Z])$",
        },
    )
    rate_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "rateName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    combination_with_parking_fee: bool | None = field(
        default=None,
        metadata={
            "name": "combinationWithParkingFee",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    maximum_delivery_fee: Decimal | None = field(
        default=None,
        metadata={
            "name": "maximumDeliveryFee",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
            "total_digits": 8,
            "fraction_digits": 2,
        },
    )
    minimum_delivery_fee: Decimal | None = field(
        default=None,
        metadata={
            "name": "minimumDeliveryFee",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
            "total_digits": 8,
            "fraction_digits": 2,
        },
    )
    discount: float | None = field(
        default=None,
        metadata={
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
    payment: Payment | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    energy_price: list[EnergyPrice] = field(
        default_factory=list,
        metadata={
            "name": "energyPrice",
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
    energy_rate_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_energyRateExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
