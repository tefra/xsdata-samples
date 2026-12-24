from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_rolling_stock_item_ref_structure_type import (
    NameOfClassRollingStockItemRefStructureType,
)
from .vehicle_ref_structure import VehicleRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RollingStockItemRefStructure(VehicleRefStructure):
    name_of_ref_class: NameOfClassRollingStockItemRefStructureType | None = (
        field(
            default=None,
            metadata={
                "name": "nameOfRefClass",
                "type": "Attribute",
            },
        )
    )
