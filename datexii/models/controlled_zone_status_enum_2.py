from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.controlled_zone_status_enum_1 import (
    ControlledZoneStatusEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class ControlledZoneStatusEnum2:
    class Meta:
        name = "_ControlledZoneStatusEnum"

    value: ControlledZoneStatusEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
