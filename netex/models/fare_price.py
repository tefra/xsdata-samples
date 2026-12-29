from __future__ import annotations

from dataclasses import dataclass

from .fare_price_versioned_child_structure import (
    FarePriceVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FarePrice(FarePriceVersionedChildStructure):
    """
    A set of all possible price features for a Fare element.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
