from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_pricing_rule_ref_structure_type import (
    NameOfClassTypeOfPricingRuleRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfPricingRuleRefStructure(TypeOfValueRefStructure):
    """
    Type for Reference to a TYPE OF PRICING RULE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfPricingRuleRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfPricingRuleRefStructureType = field(
        default=NameOfClassTypeOfPricingRuleRefStructureType.TYPE_OF_PRICING_RULE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
