from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_rental_penalty_policy_ref_structure_type import (
    NameOfClassRentalPenaltyPolicyRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RentalPenaltyPolicyRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to a RENTAL PENALTY POLICY usage parameter.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RentalPenaltyPolicyRefStructure
    """

    name_of_ref_class: NameOfClassRentalPenaltyPolicyRefStructureType = field(
        default=NameOfClassRentalPenaltyPolicyRefStructureType.RENTAL_PENALTY_POLICY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
