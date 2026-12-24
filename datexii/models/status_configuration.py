from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.parking_place_status_enum_2 import ParkingPlaceStatusEnum2
from datexii.models.rgb_colour import RgbColour
from datexii.models.thresholds import Thresholds

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class StatusConfiguration:
    parking_status: ParkingPlaceStatusEnum2 = field(
        metadata={
            "name": "parkingStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    thresholds: Thresholds = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    status_colour_mapping: RgbColour | None = field(
        default=None,
        metadata={
            "name": "statusColourMapping",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    status_configuration_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_statusConfigurationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
