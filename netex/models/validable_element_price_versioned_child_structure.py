from __future__ import annotations

from dataclasses import dataclass, field

from .fare_price_versioned_child_structure import (
    FarePriceVersionedChildStructure,
)
from .validable_element_ref import ValidableElementRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ValidableElementPriceVersionedChildStructure(
    FarePriceVersionedChildStructure
):
    """
    Type for a VALIDABLE ELEMENT PRICE.
    """

    class Meta:
        name = "ValidableElementPrice_VersionedChildStructure"

    validable_element_ref: ValidableElementRef | None = field(
        default=None,
        metadata={
            "name": "ValidableElementRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
