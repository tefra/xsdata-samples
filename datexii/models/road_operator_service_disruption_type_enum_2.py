from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.road_operator_service_disruption_type_enum_1 import (
    RoadOperatorServiceDisruptionTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class RoadOperatorServiceDisruptionTypeEnum2:
    class Meta:
        name = "_RoadOperatorServiceDisruptionTypeEnum"

    value: RoadOperatorServiceDisruptionTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
