from __future__ import annotations

from dataclasses import dataclass, field

from .tractive_rolling_stock_item_version_structure import (
    TractiveRollingStockItemVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TractiveRollingStockItem(TractiveRollingStockItemVersionStructure):
    """
    A powered item of rolling stock, such as a specific locomotive or
    powered railcar. +v2.0.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
