from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.multilingual_string import MultilingualString
from datexii.models.operating_hours_specification_2 import (
    OperatingHoursSpecification2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class OperatingHoursTable2:
    class Meta:
        name = "OperatingHoursTable"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    version_time: XmlDateTime = field(
        metadata={
            "name": "versionTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        }
    )
    information_manager: InternationalIdentifier | None = field(
        default=None,
        metadata={
            "name": "informationManager",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    operating_hours_specification: list[OperatingHoursSpecification2] = field(
        default_factory=list,
        metadata={
            "name": "operatingHoursSpecification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "min_occurs": 1,
        },
    )
    operating_hours_table_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_operatingHoursTableExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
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
