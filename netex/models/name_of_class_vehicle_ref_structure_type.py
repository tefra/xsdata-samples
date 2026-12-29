from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehicleRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    Vehicle.
    """

    TRACTIVE_ROLLING_STOCK_ITEM = "TractiveRollingStockItem"
    TRAILING_ROLLING_STOCK_ITEM = "TrailingRollingStockItem"
    VEHICLE = "Vehicle"
