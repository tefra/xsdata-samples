from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.rate_line_collection_2 import RateLineCollection2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class RelativeTimeRates2(RateLineCollection2):
    class Meta:
        name = "RelativeTimeRates"

    reference_time_start: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "referenceTimeStart",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    reference_time_end: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "referenceTimeEnd",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    relative_time_rates_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_relativeTimeRatesExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
