from __future__ import annotations

from dataclasses import dataclass

from .type_of_rolling_stock_value_structure import (
    TypeOfRollingStockValueStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfRollingStock(TypeOfRollingStockValueStructure):
    """
    A classification of a ROLLING STOCK ITEM according to its functional
    purpose. +v1.1.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
