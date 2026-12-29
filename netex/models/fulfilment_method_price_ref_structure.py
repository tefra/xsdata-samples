from __future__ import annotations

from dataclasses import dataclass, field

from .fare_price_ref_structure import FarePriceRefStructure
from .name_of_class_fulfilment_method_price_ref_structure_type import (
    NameOfClassFulfilmentMethodPriceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FulfilmentMethodPriceRefStructure(FarePriceRefStructure):
    """
    Type for Reference to a FULFILMENT METHOD PRICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FulfilmentMethodPriceRefStructure
    """

    name_of_ref_class: NameOfClassFulfilmentMethodPriceRefStructureType = field(
        default=NameOfClassFulfilmentMethodPriceRefStructureType.FULFILMENT_METHOD_PRICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
