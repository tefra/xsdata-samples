from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


class MaintenanceVehicleActionsEnum1(StrEnum):
    MAINTENANCE_ACTION = "maintenanceAction"
    MAINTENANCE_VEHICLES_MERGING_INTO_TRAFFIC_FLOW = (
        "maintenanceVehiclesMergingIntoTrafficFlow"
    )
    SLOW_MOVING = "slowMoving"
    STOPPING_TO_SERVICE_EQUIPMENTS = "stoppingToServiceEquipments"
    EXTENDED = "_extended"
