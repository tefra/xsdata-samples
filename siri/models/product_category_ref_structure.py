from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ProductCategoryRefStructure:
    """
    Type for reference to a TYPE OF PRODUCT CATEGORY.
    """

    value: str = field()
