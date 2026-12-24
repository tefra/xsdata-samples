from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.network_management import NetworkManagement
from datexii.models.road_or_carriageway_or_lane_management_type_enum_2 import (
    RoadOrCarriagewayOrLaneManagementTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class RoadOrCarriagewayOrLaneManagement(NetworkManagement):
    road_or_carriageway_or_lane_management_type: RoadOrCarriagewayOrLaneManagementTypeEnum2 = field(
        metadata={
            "name": "roadOrCarriagewayOrLaneManagementType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    minimum_car_occupancy: int | None = field(
        default=None,
        metadata={
            "name": "minimumCarOccupancy",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    road_or_carriageway_or_lane_management_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_roadOrCarriagewayOrLaneManagementExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/situation",
            },
        )
    )
