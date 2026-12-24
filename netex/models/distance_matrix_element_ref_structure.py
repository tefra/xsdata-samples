from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_distance_matrix_element_ref_structure_type import (
    NameOfClassDistanceMatrixElementRefStructureType,
)
from .priceable_object_ref_structure import PriceableObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DistanceMatrixElementRefStructure(PriceableObjectRefStructure):
    name_of_ref_class: NameOfClassDistanceMatrixElementRefStructureType = field(
        default=NameOfClassDistanceMatrixElementRefStructureType.DISTANCE_MATRIX_ELEMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
