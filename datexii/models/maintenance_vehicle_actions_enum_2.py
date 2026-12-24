from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.maintenance_vehicle_actions_enum_1 import (
    MaintenanceVehicleActionsEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class MaintenanceVehicleActionsEnum2:
    class Meta:
        name = "_MaintenanceVehicleActionsEnum"

    value: MaintenanceVehicleActionsEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
