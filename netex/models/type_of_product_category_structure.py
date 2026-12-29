from __future__ import annotations

from dataclasses import dataclass, field

from .external_object_ref_structure import ExternalObjectRefStructure
from .presentation_structure import PresentationStructure
from .type_of_entity_version_structure import TypeOfEntityVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfProductCategoryStructure(TypeOfEntityVersionStructure):
    """
    Type for a TYPE OF PRODUCT CATEGORY.

    Attributes:
        external_product_category_ref: An alternative code that uniquely
            identifies the PRODUCT CATEGORY. Specifically for use in
            AVMS systems that require an alias, if code is different
            from main identifier. For VDV compatibility. DEPRECATED -
            use privateCodes -v2.0
        presentation: The presentation colours to use for this TYPE OF
            PRODUCT CATEGORY. +v2.1
    """

    external_product_category_ref: ExternalObjectRefStructure | None = field(
        default=None,
        metadata={
            "name": "ExternalProductCategoryRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    presentation: PresentationStructure | None = field(
        default=None,
        metadata={
            "name": "Presentation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
