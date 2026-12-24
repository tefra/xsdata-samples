from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.road_maintenance_type_enum_1 import (
    RoadMaintenanceTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class RoadMaintenanceTypeEnum2:
    class Meta:
        name = "_RoadMaintenanceTypeEnum"

    value: RoadMaintenanceTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
