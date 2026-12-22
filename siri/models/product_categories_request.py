from __future__ import annotations

from dataclasses import dataclass

from siri.models.product_categories_discovery_request_structure import (
    ProductCategoriesDiscoveryRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ProductCategoriesRequest(ProductCategoriesDiscoveryRequestStructure):
    """
    Requests a list of the Product Categories covered by a Producer.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
