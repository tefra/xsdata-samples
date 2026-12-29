from __future__ import annotations

from dataclasses import dataclass, field

from .fare_product_version_structure import FareProductVersionStructure
from .preassigned_fare_product_enumeration import (
    PreassignedFareProductEnumeration,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PreassignedFareProductVersionStructure(FareProductVersionStructure):
    """
    Type for PREASSIGNED FARE PRODUCT.

    Attributes:
        product_type: Classification of PREASSIGNED FARE PRODUCT. +v1.1
    """

    class Meta:
        name = "PreassignedFareProduct_VersionStructure"

    product_type: PreassignedFareProductEnumeration | None = field(
        default=None,
        metadata={
            "name": "ProductType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
