from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTypeOfSalesOfferPackageRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TypeOfSalesOfferPackage.
    """

    TYPE_OF_ENTITY = "TypeOfEntity"
    TYPE_OF_SALES_OFFER_PACKAGE = "TypeOfSalesOfferPackage"
