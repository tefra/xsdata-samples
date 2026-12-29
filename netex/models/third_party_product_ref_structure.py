from __future__ import annotations

from dataclasses import dataclass, field

from .fare_product_ref_structure import FareProductRefStructure
from .name_of_class_third_party_product_ref_structure_type import (
    NameOfClassThirdPartyProductRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ThirdPartyProductRefStructure(FareProductRefStructure):
    """
    Type for Reference to a THIRD PARTY PRODUCT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ThirdPartyProductRefStructure
    """

    name_of_ref_class: NameOfClassThirdPartyProductRefStructureType = field(
        default=NameOfClassThirdPartyProductRefStructureType.THIRD_PARTY_PRODUCT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
