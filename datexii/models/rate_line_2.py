from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from xsdata.models.datatype import XmlDuration, XmlTime

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.rate_line_tax_2 import RateLineTax2
from datexii.models.rate_line_type_enum_4 import RateLineTypeEnum4
from datexii.models.rate_line_usage_conditions_type_enum_2 import (
    RateLineUsageConditionsTypeEnum2,
)
from datexii.models.surcharge_2 import Surcharge2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class RateLine2:
    class Meta:
        name = "RateLine"

    rate_line_type: RateLineTypeEnum4 = field(
        metadata={
            "name": "rateLineType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        }
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    duration_start: XmlTime | None = field(
        default=None,
        metadata={
            "name": "durationStart",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    duration_end: XmlTime | None = field(
        default=None,
        metadata={
            "name": "durationEnd",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    increment_period: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "incrementPeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    value: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "total_digits": 8,
            "fraction_digits": 2,
        }
    )
    min_value: Decimal | None = field(
        default=None,
        metadata={
            "name": "minValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "total_digits": 8,
            "fraction_digits": 2,
        },
    )
    max_value: Decimal | None = field(
        default=None,
        metadata={
            "name": "maxValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "total_digits": 8,
            "fraction_digits": 2,
        },
    )
    usage_condition: RateLineUsageConditionsTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "usageCondition",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    usage_duration_limitation: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "usageDurationLimitation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    usage_count_limitation: int | None = field(
        default=None,
        metadata={
            "name": "usageCountLimitation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    surcharge: list[Surcharge2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    rate_line_tax: list[RateLineTax2] = field(
        default_factory=list,
        metadata={
            "name": "rateLineTax",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    rate_line_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_rateLineExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    sequence: int = field(
        metadata={
            "type": "Attribute",
        }
    )
