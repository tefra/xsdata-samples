from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.road_information import RoadInformation

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class AccessRoad:
    distance: int | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    road_information: RoadInformation = field(
        metadata={
            "name": "roadInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    access_road_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_accessRoadExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
