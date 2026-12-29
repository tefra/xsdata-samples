from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_fulfilment_method_ref_structure_type import (
    NameOfClassFulfilmentMethodRefStructureType,
)
from .priceable_object_ref_structure import PriceableObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FulfilmentMethodRefStructure(PriceableObjectRefStructure):
    """
    Type for Reference to a FULFILMENT METHOD.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FulfilmentMethodRefStructure
    """

    name_of_ref_class: NameOfClassFulfilmentMethodRefStructureType = field(
        default=NameOfClassFulfilmentMethodRefStructureType.FULFILMENT_METHOD,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
