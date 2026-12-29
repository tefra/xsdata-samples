from __future__ import annotations

from dataclasses import dataclass, field

from .fare_product_version_structure import FareProductVersionStructure
from .usage_discount_right_enumeration import UsageDiscountRightEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class UsageDiscountRightVersionStructure(FareProductVersionStructure):
    """
    Type for USAGE DISCOUNT RIGHT.

    Attributes:
        product_type: Classification of USAGE DISCOUNT RIGHT. +v1.1
    """

    class Meta:
        name = "UsageDiscountRight_VersionStructure"

    product_type: UsageDiscountRightEnumeration | None = field(
        default=None,
        metadata={
            "name": "ProductType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
