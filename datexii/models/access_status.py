from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.parking_status_information import ParkingStatusInformation

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class AccessStatus(ParkingStatusInformation):
    entrance_full: bool | None = field(
        default=None,
        metadata={
            "name": "entranceFull",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    access_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_accessStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
