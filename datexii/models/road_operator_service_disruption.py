from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.road_operator_service_disruption_type_enum_2 import (
    RoadOperatorServiceDisruptionTypeEnum2,
)
from datexii.models.service_information import ServiceInformation

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class RoadOperatorServiceDisruption(ServiceInformation):
    road_operator_service_disruption_type: list[
        RoadOperatorServiceDisruptionTypeEnum2
    ] = field(
        default_factory=list,
        metadata={
            "name": "roadOperatorServiceDisruptionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
            "min_occurs": 1,
        },
    )
    road_operator_service_disruption_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_roadOperatorServiceDisruptionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
