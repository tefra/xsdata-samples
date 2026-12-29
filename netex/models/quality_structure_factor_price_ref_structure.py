from __future__ import annotations

from dataclasses import dataclass, field

from .fare_price_ref_structure import FarePriceRefStructure
from .name_of_class_quality_structure_factor_price_ref_structure_type import (
    NameOfClassQualityStructureFactorPriceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class QualityStructureFactorPriceRefStructure(FarePriceRefStructure):
    """
    Type for Reference to a QUALITY STRUCTURE FACTOR PRICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            QualityStructureFactorPriceRefStructure
    """

    name_of_ref_class: NameOfClassQualityStructureFactorPriceRefStructureType = field(
        default=NameOfClassQualityStructureFactorPriceRefStructureType.QUALITY_STRUCTURE_FACTOR_PRICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
