from __future__ import annotations

from dataclasses import dataclass, field

from .rolling_stock_inventory_version_structure import (
    RollingStockInventoryVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RollingStockInventory(RollingStockInventoryVersionStructure):
    """
    A collection of rolling stock of any type used to assemble trains.
    +v.2.0.

    Attributes:
        id: Identifier of ROLLING STOCK ITEM.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
