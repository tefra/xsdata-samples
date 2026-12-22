from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ProductCategoryStructure:
    """
    Type for TYPE OF PRODUCT CATEGORY description.

    :ivar product_category_code: Identifier of TYPE OF PRODUCT CATEGORY
        classification. SIRI provides a recommended set of values
        covering most usages, intended to be TPEG compatible. See the
        SIRI facilities packaged.
    :ivar name: Name of classification (Unbounded since SIRI 2.0)
    :ivar icon: Icon used to represent TYPE OF PRODUCT CATEGORY.
    """

    product_category_code: str = field(
        metadata={
            "name": "ProductCategoryCode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
    icon: str | None = field(
        default=None,
        metadata={
            "name": "Icon",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
