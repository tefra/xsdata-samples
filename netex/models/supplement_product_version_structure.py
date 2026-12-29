from __future__ import annotations

from dataclasses import dataclass, field

from .fare_product_ref_structure import FareProductRefStructure
from .fare_product_refs_rel_structure import FareProductRefsRelStructure
from .preassigned_fare_product_version_structure import (
    PreassignedFareProductVersionStructure,
)
from .supplement_product_enumeration import SupplementProductEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SupplementProductVersionStructure(
    PreassignedFareProductVersionStructure
):
    """
    Type for PREASSIGNED FARE PRODUCT.

    Attributes:
        supplement_product_type: Classification of SUPPLEMENT PRODUCT.
            +v1.1
        supplement_to_fare_product_ref_or_supplement_to:
    """

    class Meta:
        name = "SupplementProduct_VersionStructure"

    supplement_product_type: SupplementProductEnumeration | None = field(
        default=None,
        metadata={
            "name": "SupplementProductType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    supplement_to_fare_product_ref_or_supplement_to: (
        FareProductRefStructure | FareProductRefsRelStructure | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "SupplementToFareProductRef",
                    "type": FareProductRefStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "supplementTo",
                    "type": FareProductRefsRelStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
