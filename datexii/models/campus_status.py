from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.campus_status_enum_2 import CampusStatusEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.parking_status_information import ParkingStatusInformation

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class CampusStatus(ParkingStatusInformation):
    status: CampusStatusEnum2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    campus_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_campusStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
