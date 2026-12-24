from __future__ import annotations

from dataclasses import dataclass

from aixm.models.navaid_equipment_monitoring_type import (
    NavaidEquipmentMonitoringType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NavaidEquipmentMonitoring(NavaidEquipmentMonitoringType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
