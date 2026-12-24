from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.controlled_zone_type_enum_1 import ControlledZoneTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class ControlledZoneTypeEnum2:
    class Meta:
        name = "_ControlledZoneTypeEnum"

    value: ControlledZoneTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
