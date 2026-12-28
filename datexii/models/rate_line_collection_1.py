from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from xsdata.models.datatype import XmlDateTime, XmlDuration, XmlTime

from datexii.models.extension_type import ExtensionType
from datexii.models.rate_line_1 import RateLine1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class RateLineCollection1:
    class Meta:
        name = "RateLineCollection"

    applicable_currency: str | None = field(
        default=None,
        metadata={
            "name": "applicableCurrency",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "max_length": 1024,
            "pattern": r"^(?:[A-Z][A-Z][A-Z])$",
        },
    )
    min_value_collection: Decimal | None = field(
        default=None,
        metadata={
            "name": "minValueCollection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "total_digits": 8,
            "fraction_digits": 2,
        },
    )
    max_value_collection: Decimal | None = field(
        default=None,
        metadata={
            "name": "maxValueCollection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "total_digits": 8,
            "fraction_digits": 2,
        },
    )
    valid_start: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "validStart",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    valid_end: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "validEnd",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    min_time: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "minTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    max_time: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "maxTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    reset_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "resetTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    tax_included: bool | None = field(
        default=None,
        metadata={
            "name": "taxIncluded",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    tax_rate: float | None = field(
        default=None,
        metadata={
            "name": "taxRate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    tax_value: Decimal | None = field(
        default=None,
        metadata={
            "name": "taxValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "total_digits": 8,
            "fraction_digits": 2,
        },
    )
    relative_times: bool | None = field(
        default=None,
        metadata={
            "name": "relativeTimes",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    rate_line: list[RateLine1] = field(
        default_factory=list,
        metadata={
            "name": "rateLine",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "min_occurs": 1,
        },
    )
    rate_line_collection_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_rateLineCollectionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    collection_sequence: int = field(
        metadata={
            "name": "collectionSequence",
            "type": "Attribute",
        }
    )
