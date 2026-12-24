from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.header_information import HeaderInformation
from datexii.models.parking_table import ParkingTable
from datexii.models.payload_publication import PayloadPublication

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingTablePublication(PayloadPublication):
    header_information: HeaderInformation | None = field(
        default=None,
        metadata={
            "name": "headerInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    parking_table: list[ParkingTable] = field(
        default_factory=list,
        metadata={
            "name": "parkingTable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
            "min_occurs": 1,
        },
    )
    parking_table_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_parkingTablePublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
