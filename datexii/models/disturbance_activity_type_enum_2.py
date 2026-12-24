from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.disturbance_activity_type_enum_1 import (
    DisturbanceActivityTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class DisturbanceActivityTypeEnum2:
    class Meta:
        name = "_DisturbanceActivityTypeEnum"

    value: DisturbanceActivityTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
