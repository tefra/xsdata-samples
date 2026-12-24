from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_price_unit_ref_structure_type import (
    NameOfClassPriceUnitRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PriceUnitRefStructure(TypeOfValueRefStructure):
    name_of_ref_class: NameOfClassPriceUnitRefStructureType = field(
        default=NameOfClassPriceUnitRefStructureType.PRICE_UNIT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
