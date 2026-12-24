from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_navaid_equipment_type import (
    AbstractNavaidEquipmentType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractNavaidEquipment(AbstractNavaidEquipmentType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
