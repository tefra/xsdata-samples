from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.header_information import HeaderInformation
from datexii.models.operating_hours_table_1 import OperatingHoursTable1
from datexii.models.payload_publication import PayloadPublication

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class OperatingHoursPublication1(PayloadPublication):
    class Meta:
        name = "OperatingHoursPublication"

    header_information: HeaderInformation | None = field(
        default=None,
        metadata={
            "name": "headerInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    operating_hours_table: list[OperatingHoursTable1] = field(
        default_factory=list,
        metadata={
            "name": "operatingHoursTable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "min_occurs": 1,
        },
    )
    operating_hours_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_operatingHoursPublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
