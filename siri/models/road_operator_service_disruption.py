from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extension_type import ExtensionType
from siri.models.non_road_event_information import NonRoadEventInformation
from siri.models.road_operator_service_disruption_type_enum import (
    RoadOperatorServiceDisruptionTypeEnum,
)

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class RoadOperatorServiceDisruption(NonRoadEventInformation):
    road_operator_service_disruption_type: list[
        RoadOperatorServiceDisruptionTypeEnum
    ] = field(
        default_factory=list,
        metadata={
            "name": "roadOperatorServiceDisruptionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            "min_occurs": 1,
        },
    )
    road_operator_service_disruption_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "roadOperatorServiceDisruptionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
