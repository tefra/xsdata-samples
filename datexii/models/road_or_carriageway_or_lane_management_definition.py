from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.network_management_definition import (
    NetworkManagementDefinition,
)
from datexii.models.road_or_carriageway_or_lane_management_type_enum_2 import (
    RoadOrCarriagewayOrLaneManagementTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class RoadOrCarriagewayOrLaneManagementDefinition(NetworkManagementDefinition):
    road_or_carriageway_or_lane_management_type: RoadOrCarriagewayOrLaneManagementTypeEnum2 = field(
        metadata={
            "name": "roadOrCarriagewayOrLaneManagementType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    minimum_car_occupancy: int | None = field(
        default=None,
        metadata={
            "name": "minimumCarOccupancy",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    road_or_carriageway_or_lane_management_definition_extension: (
        ExtensionType | None
    ) = field(
        default=None,
        metadata={
            "name": "_roadOrCarriagewayOrLaneManagementDefinitionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
