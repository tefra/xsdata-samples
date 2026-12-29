from __future__ import annotations

from dataclasses import dataclass

from .rolling_stock_item_ref_structure import RollingStockItemRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RollingStockItemRef(RollingStockItemRefStructure):
    """
    Reference to a ROLLING STOCK ITEM. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
