from __future__ import annotations

from dataclasses import dataclass

from .rolling_stock_inventory_ref_structure import (
    RollingStockInventoryRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RollingStockInventoryRef(RollingStockInventoryRefStructure):
    """
    Reference to a ROLLING STOCK INVENTORY. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
