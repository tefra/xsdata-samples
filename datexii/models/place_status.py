from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.parking_place_status_enum_2 import ParkingPlaceStatusEnum2
from datexii.models.parking_status_information import ParkingStatusInformation

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class PlaceStatus(ParkingStatusInformation):
    status: list[ParkingPlaceStatusEnum2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    parking_place_full_at_floor: list[str] = field(
        default_factory=list,
        metadata={
            "name": "parkingPlaceFullAtFloor",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
            "max_length": 1024,
        },
    )
    declaration_valid_now: bool | None = field(
        default=None,
        metadata={
            "name": "declarationValidNow",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    place_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_placeStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
