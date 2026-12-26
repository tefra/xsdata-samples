from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.item_scheme_type import ItemSchemeType
from sdmx_ml.models.item_type import Category

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class CategorySchemeType(ItemSchemeType):
    """
    CategorySchemeType describes the structure of a category scheme.

    A category scheme is the descriptive information for an arrangement or
    division of categories into groups based on characteristics, which the
    objects have in common. This provides for a simple, leveled hierarchy
    or categories.
    """

    choice: tuple[Category, ...] = field(
        default_factory=tuple,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "Category",
                    "type": Category,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
            ),
        },
    )
