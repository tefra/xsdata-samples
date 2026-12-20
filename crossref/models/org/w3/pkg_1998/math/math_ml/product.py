from __future__ import annotations

from dataclasses import dataclass

from crossref.models.org.w3.pkg_1998.math.math_ml.product_class import (
    ProductType,
)

__NAMESPACE__ = "http://www.w3.org/1998/Math/MathML"


@dataclass(kw_only=True)
class Product(ProductType):
    class Meta:
        name = "product"
        namespace = "http://www.w3.org/1998/Math/MathML"
