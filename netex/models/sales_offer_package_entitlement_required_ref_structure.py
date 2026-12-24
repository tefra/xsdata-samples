from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_sales_offer_package_entitlement_required_ref_structure_type import (
    NameOfClassSalesOfferPackageEntitlementRequiredRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SalesOfferPackageEntitlementRequiredRefStructure(
    UsageParameterRefStructure
):
    name_of_ref_class: NameOfClassSalesOfferPackageEntitlementRequiredRefStructureType = field(
        default=NameOfClassSalesOfferPackageEntitlementRequiredRefStructureType.SALES_OFFER_PACKAGE_ENTITLEMENT_REQUIRED,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
