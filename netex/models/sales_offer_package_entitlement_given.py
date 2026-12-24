from __future__ import annotations

from dataclasses import dataclass, field

from .sales_offer_package_entitlement_given_version_structure import (
    SalesOfferPackageEntitlementGivenVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SalesOfferPackageEntitlementGiven(
    SalesOfferPackageEntitlementGivenVersionStructure
):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
