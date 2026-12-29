from __future__ import annotations

from dataclasses import dataclass, field

from .interchange_ref_structure import InterchangeRefStructure
from .name_of_class_interchange_rule_ref_structure_type import (
    NameOfClassInterchangeRuleRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class InterchangeRuleRefStructure(InterchangeRefStructure):
    """
    Type for a reference to an INTERCHANGE RULE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            InterchangeRuleRefStructure
    """

    name_of_ref_class: NameOfClassInterchangeRuleRefStructureType = field(
        default=NameOfClassInterchangeRuleRefStructureType.INTERCHANGE_RULE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
