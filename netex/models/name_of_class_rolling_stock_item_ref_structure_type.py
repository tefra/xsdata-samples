from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassRollingStockItemRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    RollingStockItem.
    """

    TRACTIVE_ROLLING_STOCK_ITEM = "TractiveRollingStockItem"
    TRAILING_ROLLING_STOCK_ITEM = "TrailingRollingStockItem"
