from __future__ import annotations

from dataclasses import dataclass, field

from .access_right_in_product_versioned_child_structure import (
    AccessRightInProductVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessRightInProduct(AccessRightInProductVersionedChildStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
