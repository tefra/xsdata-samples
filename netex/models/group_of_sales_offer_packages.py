from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_sales_offer_packages_version_structure import (
    GroupOfSalesOfferPackagesVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfSalesOfferPackages(GroupOfSalesOfferPackagesVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
