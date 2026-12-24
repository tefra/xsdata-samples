from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_value_ref_structure_type import (
    NameOfClassTypeOfValueRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PricingRuleRefStructure(TypeOfValueRefStructure):
    name_of_ref_class: NameOfClassTypeOfValueRefStructureType = field(
        default=NameOfClassTypeOfValueRefStructureType.PRICING_RULE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
