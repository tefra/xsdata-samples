from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.maintenance_vehicle_actions_enum_2 import (
    MaintenanceVehicleActionsEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class MaintenanceVehicles:
    number_of_maintenance_vehicles: int | None = field(
        default=None,
        metadata={
            "name": "numberOfMaintenanceVehicles",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    maintenance_vehicle_actions: list[MaintenanceVehicleActionsEnum2] = field(
        default_factory=list,
        metadata={
            "name": "maintenanceVehicleActions",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    maintenance_vehicles_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_maintenanceVehiclesExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
