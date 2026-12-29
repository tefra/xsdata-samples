from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_eligibility_change_policy_ref_structure_type import (
    NameOfClassEligibilityChangePolicyRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EligibilityChangePolicyRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to an ELIGIBILITY CHANGE POLICY usage parameter.

    Attributes:
        name_of_ref_class: Automatic reference class for
            EligibilityChangePolicyRefStructure
    """

    name_of_ref_class: NameOfClassEligibilityChangePolicyRefStructureType = field(
        default=NameOfClassEligibilityChangePolicyRefStructureType.ELIGIBILITY_CHANGE_POLICY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
