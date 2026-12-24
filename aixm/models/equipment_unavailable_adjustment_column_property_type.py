from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.equipment_unavailable_adjustment_column import (
    EquipmentUnavailableAdjustmentColumn,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class EquipmentUnavailableAdjustmentColumnPropertyType(
    AbstractAixmpropertyType
):
    equipment_unavailable_adjustment_column: (
        EquipmentUnavailableAdjustmentColumn | None
    ) = field(
        metadata={
            "name": "EquipmentUnavailableAdjustmentColumn",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
