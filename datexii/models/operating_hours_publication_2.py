from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.header_information import HeaderInformation
from datexii.models.operating_hours_table_2 import OperatingHoursTable2
from datexii.models.payload_publication import PayloadPublication

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class OperatingHoursPublication2(PayloadPublication):
    class Meta:
        name = "OperatingHoursPublication"

    header_information: HeaderInformation | None = field(
        default=None,
        metadata={
            "name": "headerInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    operating_hours_table: list[OperatingHoursTable2] = field(
        default_factory=list,
        metadata={
            "name": "operatingHoursTable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "min_occurs": 1,
        },
    )
    operating_hours_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_operatingHoursPublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
