from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from xsdata.models.datatype import XmlDuration, XmlTime

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.rate_line_tax_1 import RateLineTax1
from datexii.models.rate_line_type_enum_3 import RateLineTypeEnum3
from datexii.models.rate_usage_conditions_type_enum_2 import (
    RateUsageConditionsTypeEnum2,
)
from datexii.models.surcharge_1 import Surcharge1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class RateLine1:
    class Meta:
        name = "RateLine"

    rate_line_type: RateLineTypeEnum3 = field(
        metadata={
            "name": "rateLineType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        }
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    duration_start: XmlTime | None = field(
        default=None,
        metadata={
            "name": "durationStart",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    duration_end: XmlTime | None = field(
        default=None,
        metadata={
            "name": "durationEnd",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    increment_period: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "incrementPeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    value: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "total_digits": 8,
            "fraction_digits": 2,
        }
    )
    min_value: Decimal | None = field(
        default=None,
        metadata={
            "name": "minValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "total_digits": 8,
            "fraction_digits": 2,
        },
    )
    max_value: Decimal | None = field(
        default=None,
        metadata={
            "name": "maxValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "total_digits": 8,
            "fraction_digits": 2,
        },
    )
    usage_condition: RateUsageConditionsTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "usageCondition",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    surcharge: list[Surcharge1] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    rate_line_tax: list[RateLineTax1] = field(
        default_factory=list,
        metadata={
            "name": "rateLineTax",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    rate_line_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_rateLineExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    sequence: int = field(
        metadata={
            "type": "Attribute",
        }
    )
