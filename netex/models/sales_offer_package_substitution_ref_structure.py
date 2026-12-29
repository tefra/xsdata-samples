from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_ref_structure import AssignmentRefStructure
from .name_of_class_sales_offer_package_substitution_ref_structure_type import (
    NameOfClassSalesOfferPackageSubstitutionRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SalesOfferPackageSubstitutionRefStructure(AssignmentRefStructure):
    """
    Type for Reference to a SALES OFFER PACKAGE SUBSTITUTION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SalesOfferPackageSubstitutionRefStructure
    """

    name_of_ref_class: NameOfClassSalesOfferPackageSubstitutionRefStructureType = field(
        default=NameOfClassSalesOfferPackageSubstitutionRefStructureType.SALES_OFFER_PACKAGE_SUBSTITUTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
