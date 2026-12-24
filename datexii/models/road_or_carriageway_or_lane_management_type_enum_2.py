from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.road_or_carriageway_or_lane_management_type_enum_1 import (
    RoadOrCarriagewayOrLaneManagementTypeEnum1,
)
from datexii.models.road_or_carriageway_or_lane_management_type_enum_extension_type import (
    RoadOrCarriagewayOrLaneManagementTypeEnumExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class RoadOrCarriagewayOrLaneManagementTypeEnum2:
    class Meta:
        name = "_RoadOrCarriagewayOrLaneManagementTypeEnum"

    value: RoadOrCarriagewayOrLaneManagementTypeEnum1 = field()
    extended_value: (
        RoadOrCarriagewayOrLaneManagementTypeEnumExtensionType | None
    ) = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
