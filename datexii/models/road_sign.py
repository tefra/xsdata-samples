from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.gdd_pictogram_identification_1 import (
    GddPictogramIdentification1,
)
from datexii.models.multilingual_string import MultilingualString
from datexii.models.point_location import PointLocation

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class RoadSign:
    picture_of_road_sign: bytes | None = field(
        default=None,
        metadata={
            "name": "pictureOfRoadSign",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "format": "base64",
        },
    )
    url_to_road_sign: str | None = field(
        default=None,
        metadata={
            "name": "urlToRoadSign",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    national_sign_id: str | None = field(
        default=None,
        metadata={
            "name": "nationalSignID",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "max_length": 1024,
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    gdd_pictogram_identification: GddPictogramIdentification1 | None = field(
        default=None,
        metadata={
            "name": "gddPictogramIdentification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    location_of_sign: list[PointLocation] = field(
        default_factory=list,
        metadata={
            "name": "locationOfSign",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    road_sign_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_roadSignExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
