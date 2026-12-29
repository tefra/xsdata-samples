from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_product_category_ref_structure_type import (
    NameOfClassTypeOfProductCategoryRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfProductCategoryRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF PRODUCT CATEGORY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfProductCategoryRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfProductCategoryRefStructureType = field(
        default=NameOfClassTypeOfProductCategoryRefStructureType.TYPE_OF_PRODUCT_CATEGORY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
