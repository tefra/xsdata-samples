from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.navaid_equipment_distance import NavaidEquipmentDistance

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NavaidEquipmentDistancePropertyType(AbstractAixmpropertyType):
    navaid_equipment_distance: NavaidEquipmentDistance | None = field(
        metadata={
            "name": "NavaidEquipmentDistance",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
