from __future__ import annotations

from dataclasses import dataclass, field

from .authority_ref import AuthorityRef
from .entity_in_version_structure import DataManagedObjectStructure
from .multilingual_string import MultilingualString
from .operator_ref import OperatorRef
from .rolling_stock_items_rel_structure import RollingStockItemsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RollingStockInventoryVersionStructure(DataManagedObjectStructure):
    """
    Type for a ROLLING STOCK INVENTORY.

    Attributes:
        name: Name of ROLLING STOCK INVENTORY
        transport_organisation_ref:
        rolling_stock_items: Facilities found in ROLLING STOCK ITEM.
    """

    class Meta:
        name = "RollingStockInventory_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    transport_organisation_ref: AuthorityRef | OperatorRef | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AuthorityRef",
                    "type": AuthorityRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "OperatorRef",
                    "type": OperatorRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    rolling_stock_items: RollingStockItemsRelStructure | None = field(
        default=None,
        metadata={
            "name": "rollingStockItems",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
