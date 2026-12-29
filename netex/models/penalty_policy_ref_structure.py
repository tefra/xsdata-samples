from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_penalty_policy_ref_structure_type import (
    NameOfClassPenaltyPolicyRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PenaltyPolicyRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to a PENALTY POLICY usage parameter.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PenaltyPolicyRefStructure
    """

    name_of_ref_class: NameOfClassPenaltyPolicyRefStructureType = field(
        default=NameOfClassPenaltyPolicyRefStructureType.PENALTY_POLICY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
