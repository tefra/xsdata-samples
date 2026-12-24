from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.operating_hours_1 import OperatingHours1
from datexii.models.overall_period import OverallPeriod

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class OperatingHoursSpecification1(OperatingHours1):
    class Meta:
        name = "OperatingHoursSpecification"

    last_updated: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "lastUpdated",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    label: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "max_length": 1024,
        },
    )
    operating_all_year: bool | None = field(
        default=None,
        metadata={
            "name": "operatingAllYear",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    url_link_address: str | None = field(
        default=None,
        metadata={
            "name": "urlLinkAddress",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    overall_period: OverallPeriod = field(
        metadata={
            "name": "overallPeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        }
    )
    operating_hours_specification_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_operatingHoursSpecificationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
