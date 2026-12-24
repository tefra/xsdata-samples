from __future__ import annotations

from dataclasses import dataclass

from aixm.models.equipment_unavailable_adjustment_column_type import (
    EquipmentUnavailableAdjustmentColumnType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class EquipmentUnavailableAdjustmentColumn(
    EquipmentUnavailableAdjustmentColumnType
):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
