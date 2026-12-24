from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.roadworks_duration_enum_1 import RoadworksDurationEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class RoadworksDurationEnum2:
    class Meta:
        name = "_RoadworksDurationEnum"

    value: RoadworksDurationEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
