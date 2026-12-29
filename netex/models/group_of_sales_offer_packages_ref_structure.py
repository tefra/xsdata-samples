from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure
from .name_of_class_group_of_sales_offer_packages_ref_structure_type import (
    NameOfClassGroupOfSalesOfferPackagesRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfSalesOfferPackagesRefStructure(GroupOfEntitiesRefStructure):
    """
    Type for Reference to a GROUP OF SALES OFFER PACKAGEs.

    Attributes:
        name_of_ref_class: Automatic reference class for
            GroupOfSalesOfferPackagesRefStructure
    """

    name_of_ref_class: NameOfClassGroupOfSalesOfferPackagesRefStructureType = field(
        default=NameOfClassGroupOfSalesOfferPackagesRefStructureType.GROUP_OF_SALES_OFFER_PACKAGES,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
