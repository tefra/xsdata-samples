from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.multilingual_string import MultilingualString
from datexii.models.operating_hours_specification_1 import (
    OperatingHoursSpecification1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class OperatingHoursTable1:
    class Meta:
        name = "OperatingHoursTable"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    version_time: XmlDateTime = field(
        metadata={
            "name": "versionTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        }
    )
    information_manager: InternationalIdentifier | None = field(
        default=None,
        metadata={
            "name": "informationManager",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    operating_hours_specification: list[OperatingHoursSpecification1] = field(
        default_factory=list,
        metadata={
            "name": "operatingHoursSpecification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "min_occurs": 1,
        },
    )
    operating_hours_table_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_operatingHoursTableExtension",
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
