from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_version_structure import AssignmentVersionStructure
from .sales_offer_package_ref import SalesOfferPackageRef
from .sales_offer_package_ref_structure import SalesOfferPackageRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SalesOfferPackageSubstitutionVersionStructure(
    AssignmentVersionStructure
):
    """
    Type for SALES OFFER PACKAGE SUBSTITUTION.

    Attributes:
        sales_offer_package_ref:
        with_sales_offer_package_ref: SALES OFFER PACKAGE that may be
            used to substitute base SALES OFFER PACKAGE.
    """

    class Meta:
        name = "SalesOfferPackageSubstitution_VersionStructure"

    sales_offer_package_ref: SalesOfferPackageRef | None = field(
        default=None,
        metadata={
            "name": "SalesOfferPackageRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    with_sales_offer_package_ref: SalesOfferPackageRefStructure = field(
        metadata={
            "name": "WithSalesOfferPackageRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
