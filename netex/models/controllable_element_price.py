from __future__ import annotations

from dataclasses import dataclass, field

from .controllable_element_price_versioned_child_structure import (
    ControllableElementPriceVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ControllableElementPrice(
    ControllableElementPriceVersionedChildStructure
):
    """
    A set of all possible price features of a CONTROLLABLE ELEMENT ELEMENT:
    default total price, discount in value or percentage etc.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
