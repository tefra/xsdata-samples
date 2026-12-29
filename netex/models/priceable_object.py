from __future__ import annotations

from dataclasses import dataclass

from .priceable_object_version_structure import PriceableObjectVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PriceableObject(PriceableObjectVersionStructure):
    """
    An element that may have a FARE PRICE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
