from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.rate_line_collection_1 import RateLineCollection1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class RelativeTimeRates1(RateLineCollection1):
    class Meta:
        name = "RelativeTimeRates"

    reference_time_start: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "referenceTimeStart",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    reference_time_end: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "referenceTimeEnd",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    relative_time_rates_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_relativeTimeRatesExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
