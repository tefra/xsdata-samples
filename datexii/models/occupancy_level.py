from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.parking_occupancy_enum_2 import ParkingOccupancyEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class OccupancyLevel:
    occupany_indicator: ParkingOccupancyEnum2 = field(
        metadata={
            "name": "occupanyIndicator",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    occupancy_level_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_occupancyLevelExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
