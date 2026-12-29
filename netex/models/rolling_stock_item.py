from __future__ import annotations

from dataclasses import dataclass, field

from .rolling_stock_item_version_structure import (
    RollingStockItemVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RollingStockItem(RollingStockItemVersionStructure):
    """
    A specific instance of an elementary unit of rolling stock (e.g.,
    railcar, wagon, locomotive).

    Its properties are given by a TRAIN ELEMENT TYPE.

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
