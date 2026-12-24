from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.truck_parking_dynamic_management_enum_1 import (
    TruckParkingDynamicManagementEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class TruckParkingDynamicManagementEnum2:
    class Meta:
        name = "_TruckParkingDynamicManagementEnum"

    value: TruckParkingDynamicManagementEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
