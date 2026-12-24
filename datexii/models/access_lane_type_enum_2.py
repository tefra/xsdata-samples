from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.access_lane_type_enum_1 import AccessLaneTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class AccessLaneTypeEnum2:
    class Meta:
        name = "_AccessLaneTypeEnum"

    value: AccessLaneTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
