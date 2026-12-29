from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_validity_rule_parameter_ref_structure_type import (
    NameOfClassValidityRuleParameterRefStructureType,
)
from .validity_condition_ref_structure import ValidityConditionRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ValidityRuleParameterRefStructure(ValidityConditionRefStructure):
    """
    Type for a reference to a VALIDITY RULE PARAMETER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ValidityRuleParameterRefStructure
    """

    name_of_ref_class: NameOfClassValidityRuleParameterRefStructureType = field(
        default=NameOfClassValidityRuleParameterRefStructureType.VALIDITY_RULE_PARAMETER,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
