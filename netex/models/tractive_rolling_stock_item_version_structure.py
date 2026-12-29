from __future__ import annotations

from dataclasses import dataclass, field

from .rolling_stock_item_version_structure import (
    RollingStockItemVersionStructure,
)
from .tractive_element_type_ref import TractiveElementTypeRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TractiveRollingStockItemVersionStructure(
    RollingStockItemVersionStructure
):
    """
    Type for a TRACTIVE ROLLING STOCK ITEM.
    """

    class Meta:
        name = "TractiveRollingStockItem_VersionStructure"

    tractive_element_type_ref: TractiveElementTypeRef | None = field(
        default=None,
        metadata={
            "name": "TractiveElementTypeRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
