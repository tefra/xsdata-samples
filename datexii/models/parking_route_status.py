from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.parking_route_details_versioned_reference import (
    ParkingRouteDetailsVersionedReference,
)
from datexii.models.travel_time_data import TravelTimeData

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingRouteStatus:
    parking_route_reference: ParkingRouteDetailsVersionedReference = field(
        metadata={
            "name": "parkingRouteReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    parking_route_active: bool = field(
        metadata={
            "name": "parkingRouteActive",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    travel_time_data: list[TravelTimeData] = field(
        default_factory=list,
        metadata={
            "name": "travelTimeData",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    parking_route_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_parkingRouteStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
