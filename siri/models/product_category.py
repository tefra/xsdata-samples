from __future__ import annotations

from dataclasses import dataclass

from siri.models.product_category_structure import ProductCategoryStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ProductCategory(ProductCategoryStructure):
    """
    Category for classification of a journey as a Product.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
