from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.navaid_equipment_monitoring import NavaidEquipmentMonitoring

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NavaidEquipmentMonitoringPropertyType(AbstractAixmpropertyType):
    navaid_equipment_monitoring: NavaidEquipmentMonitoring | None = field(
        metadata={
            "name": "NavaidEquipmentMonitoring",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
