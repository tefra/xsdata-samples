from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_sales_offer_package_entitlement_given_ref_structure_type import (
    NameOfClassSalesOfferPackageEntitlementGivenRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SalesOfferPackageEntitlementGivenRefStructure(
    UsageParameterRefStructure
):
    """
    Type for Reference to a SALES OFFER ENTITLEMENT GIVEN parameter.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SalesOfferPackageEntitlementGivenRefStructure
    """

    name_of_ref_class: NameOfClassSalesOfferPackageEntitlementGivenRefStructureType = field(
        default=NameOfClassSalesOfferPackageEntitlementGivenRefStructureType.SALES_OFFER_PACKAGE_ENTITLEMENT_GIVEN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
