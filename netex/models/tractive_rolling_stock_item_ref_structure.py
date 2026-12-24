from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_tractive_rolling_stock_item_ref_structure_type import (
    NameOfClassTractiveRollingStockItemRefStructureType,
)
from .rolling_stock_item_ref_structure import RollingStockItemRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TractiveRollingStockItemRefStructure(RollingStockItemRefStructure):
    name_of_ref_class: NameOfClassTractiveRollingStockItemRefStructureType = field(
        default=NameOfClassTractiveRollingStockItemRefStructureType.TRACTIVE_ROLLING_STOCK_ITEM,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
