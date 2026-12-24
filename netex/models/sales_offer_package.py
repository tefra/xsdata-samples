from __future__ import annotations

from dataclasses import dataclass, field

from .sales_offer_package_version_structure import (
    SalesOfferPackageVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SalesOfferPackage(SalesOfferPackageVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
