from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_capping_rule_ref_structure_type import (
    NameOfClassCappingRuleRefStructureType,
)
from .priceable_object_ref_structure import PriceableObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CappingRuleRefStructure(PriceableObjectRefStructure):
    """
    Type for Reference to a CAPPING RULE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CappingRuleRefStructure
    """

    name_of_ref_class: NameOfClassCappingRuleRefStructureType = field(
        default=NameOfClassCappingRuleRefStructureType.CAPPING_RULE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
