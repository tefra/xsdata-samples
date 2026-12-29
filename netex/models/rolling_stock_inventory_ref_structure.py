from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_rolling_stock_inventory_ref_structure_type import (
    NameOfClassRollingStockInventoryRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RollingStockInventoryRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a ROLLING STOCK INVENTORY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RollingStockInventoryRefStructure
    """

    name_of_ref_class: NameOfClassRollingStockInventoryRefStructureType = field(
        default=NameOfClassRollingStockInventoryRefStructureType.ROLLING_STOCK_INVENTORY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
