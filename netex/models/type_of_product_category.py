from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_product_category_structure import TypeOfProductCategoryStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfProductCategory(TypeOfProductCategoryStructure):
    """
    Classification of a PRODUCT CATEGORY.

    Attributes:
        id: Reference to a TYPE OF PRODUCT CATEGORY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
