from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.pedestrian_access_style_enum_1 import (
    PedestrianAccessStyleEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class PedestrianAccessStyleEnum2:
    class Meta:
        name = "_PedestrianAccessStyleEnum"

    value: PedestrianAccessStyleEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
