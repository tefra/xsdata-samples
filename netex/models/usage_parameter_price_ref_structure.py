from __future__ import annotations

from dataclasses import dataclass, field

from .fare_price_ref_structure import FarePriceRefStructure
from .name_of_class_usage_parameter_price_ref_structure_type import (
    NameOfClassUsageParameterPriceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class UsageParameterPriceRefStructure(FarePriceRefStructure):
    """
    Type for Reference to a USAGE PARAMETER PRICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            UsageParameterPriceRefStructure
    """

    name_of_ref_class: NameOfClassUsageParameterPriceRefStructureType = field(
        default=NameOfClassUsageParameterPriceRefStructureType.USAGE_PARAMETER_PRICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
