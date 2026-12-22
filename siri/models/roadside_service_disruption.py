from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extension_type import ExtensionType
from siri.models.non_road_event_information import NonRoadEventInformation
from siri.models.roadside_service_disruption_type_enum import (
    RoadsideServiceDisruptionTypeEnum,
)

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class RoadsideServiceDisruption(NonRoadEventInformation):
    roadside_service_disruption_type: list[
        RoadsideServiceDisruptionTypeEnum
    ] = field(
        default_factory=list,
        metadata={
            "name": "roadsideServiceDisruptionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            "min_occurs": 1,
        },
    )
    roadside_service_disruption_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "roadsideServiceDisruptionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
