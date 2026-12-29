from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_value_ref_structure_type import (
    NameOfClassTypeOfValueRefStructureType,
)
from .pricing_rule_ref_structure import PricingRuleRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DiscountingRuleRefStructure(PricingRuleRefStructure):
    """
    Type for Reference to a DISCOUNTING RULE.

    Attributes:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
    """

    name_of_ref_class: NameOfClassTypeOfValueRefStructureType = field(
        default=NameOfClassTypeOfValueRefStructureType.DISCOUNTING_RULE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
