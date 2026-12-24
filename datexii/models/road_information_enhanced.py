from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.road_information import RoadInformation
from datexii.models.road_type_enum_4 import RoadTypeEnum4

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class RoadInformationEnhanced(RoadInformation):
    type_of_road: RoadTypeEnum4 | None = field(
        default=None,
        metadata={
            "name": "typeOfRoad",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    road_origination: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "name": "roadOrigination",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    road_information_enhanced_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_roadInformationEnhancedExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
