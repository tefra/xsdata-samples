from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.direction_enum_2 import DirectionEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.location_reference import LocationReference
from datexii.models.multilingual_string import MultilingualString
from datexii.models.parking_route import ParkingRoute
from datexii.models.parking_route_orientation_enum_2 import (
    ParkingRouteOrientationEnum2,
)
from datexii.models.parking_route_type_enum_2 import ParkingRouteTypeEnum2
from datexii.models.parking_vms import ParkingVms

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingRouteDetails(ParkingRoute):
    name: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    type_value: ParkingRouteTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    dynamic_route_management: bool | None = field(
        default=None,
        metadata={
            "name": "dynamicRouteManagement",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    icon_index: str | None = field(
        default=None,
        metadata={
            "name": "iconIndex",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
            "max_length": 1024,
        },
    )
    direction: DirectionEnum2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    orientation: list[ParkingRouteOrientationEnum2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
            "max_occurs": 2,
        },
    )
    location_reference: LocationReference | None = field(
        default=None,
        metadata={
            "name": "locationReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    parking_vms: list[ParkingVms] = field(
        default_factory=list,
        metadata={
            "name": "parkingVms",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    parking_route_details_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_parkingRouteDetailsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
