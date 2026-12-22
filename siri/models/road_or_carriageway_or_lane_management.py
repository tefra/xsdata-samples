from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.carriageway_enum import CarriagewayEnum
from siri.models.extension_type import ExtensionType
from siri.models.lane_enum import LaneEnum
from siri.models.network_management import NetworkManagement
from siri.models.road_or_carriageway_or_lane_management_type_enum import (
    RoadOrCarriagewayOrLaneManagementTypeEnum,
)

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class RoadOrCarriagewayOrLaneManagement(NetworkManagement):
    road_or_carriageway_or_lane_management_type: RoadOrCarriagewayOrLaneManagementTypeEnum = field(
        metadata={
            "name": "roadOrCarriagewayOrLaneManagementType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    minimum_car_occupancy: int | None = field(
        default=None,
        metadata={
            "name": "minimumCarOccupancy",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    specified_carriageway: list[CarriagewayEnum] = field(
        default_factory=list,
        metadata={
            "name": "specifiedCarriageway",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    specified_lane: list[LaneEnum] = field(
        default_factory=list,
        metadata={
            "name": "specifiedLane",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    road_or_carriageway_or_lane_management_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "roadOrCarriagewayOrLaneManagementExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            },
        )
    )
