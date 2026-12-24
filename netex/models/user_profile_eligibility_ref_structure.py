from __future__ import annotations

from dataclasses import dataclass, field

from .customer_eligibility_ref_structure import CustomerEligibilityRefStructure
from .name_of_class_user_profile_eligibility_ref_structure_type import (
    NameOfClassUserProfileEligibilityRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class UserProfileEligibilityRefStructure(CustomerEligibilityRefStructure):
    name_of_ref_class: NameOfClassUserProfileEligibilityRefStructureType = field(
        default=NameOfClassUserProfileEligibilityRefStructureType.USER_PROFILE_ELIGIBILITY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
