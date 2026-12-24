from __future__ import annotations

from dataclasses import dataclass, field

from .fare_price_ref_structure import FarePriceRefStructure
from .name_of_class_distance_matrix_element_price_ref_structure_type import (
    NameOfClassDistanceMatrixElementPriceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DistanceMatrixElementPriceRefStructure(FarePriceRefStructure):
    name_of_ref_class: NameOfClassDistanceMatrixElementPriceRefStructureType = field(
        default=NameOfClassDistanceMatrixElementPriceRefStructureType.DISTANCE_MATRIX_ELEMENT_PRICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
