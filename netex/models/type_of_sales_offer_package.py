from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_sales_offer_package_version_structure import (
    TypeOfSalesOfferPackageVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfSalesOfferPackage(TypeOfSalesOfferPackageVersionStructure):
    """
    A classification of SALES OFFER PACKAGEs expressing their general
    functionalities and local functional characteristics specific to the
    operator.

    Types of SALES OFFER PACKAGEs like e.g. throw-away ticket, throw-away
    ticket unit, value card, electronic purse allowing access, public
    transport credit card etc. may be used to define these categories.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
