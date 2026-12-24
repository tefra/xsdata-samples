from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.network_location import NetworkLocation
from datexii.models.road_or_carriageway_or_lane_layout_type_2 import (
    RoadOrCarriagewayOrLaneLayoutType2,
)
from datexii.models.road_or_carriageway_or_lane_status_2 import (
    RoadOrCarriagewayOrLaneStatus2,
)
from datexii.models.speed_limit import SpeedLimit
from datexii.models.type_of_regulation import TypeOfRegulation

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class AlternateRoadOrCarriagewayOrLaneLayout(TypeOfRegulation):
    road_or_carriageway_or_lane_layout_type: (
        RoadOrCarriagewayOrLaneLayoutType2 | None
    ) = field(
        default=None,
        metadata={
            "name": "roadOrCarriagewayOrLaneLayoutType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    road_or_carriageway_or_lane_status: RoadOrCarriagewayOrLaneStatus2 = field(
        metadata={
            "name": "roadOrCarriagewayOrLaneStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    temporary_markings: bool | None = field(
        default=None,
        metadata={
            "name": "temporaryMarkings",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    new_layout: NetworkLocation | None = field(
        default=None,
        metadata={
            "name": "newLayout",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    speed_limit: SpeedLimit | None = field(
        default=None,
        metadata={
            "name": "speedLimit",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    alternate_road_or_carriageway_or_lane_layout_extension: (
        ExtensionType | None
    ) = field(
        default=None,
        metadata={
            "name": "_alternateRoadOrCarriagewayOrLaneLayoutExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
