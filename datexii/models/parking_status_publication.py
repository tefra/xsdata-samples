from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.header_information import HeaderInformation
from datexii.models.parking_status_information import ParkingStatusInformation
from datexii.models.parking_table_versioned_reference import (
    ParkingTableVersionedReference,
)
from datexii.models.payload_publication import PayloadPublication

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingStatusPublication(PayloadPublication):
    parking_table_reference: list[ParkingTableVersionedReference] = field(
        default_factory=list,
        metadata={
            "name": "parkingTableReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    header_information: HeaderInformation | None = field(
        default=None,
        metadata={
            "name": "headerInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    parking_status_information: list[ParkingStatusInformation] = field(
        default_factory=list,
        metadata={
            "name": "parkingStatusInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
            "min_occurs": 1,
        },
    )
    parking_status_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_parkingStatusPublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
