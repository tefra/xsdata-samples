from __future__ import annotations

from dataclasses import dataclass

from siri.models.product_categories_delivery_structure import (
    ProductCategoriesDeliveryStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ProductCategoriesDelivery(ProductCategoriesDeliveryStructure):
    """
    Returns the Product Categories covered by a service.

    Answers a ProductCategoriesRequest.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
