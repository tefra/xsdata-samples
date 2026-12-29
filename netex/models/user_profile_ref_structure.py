from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_user_profile_ref_structure_type import (
    NameOfClassUserProfileRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class UserProfileRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to a USER PROFILE usage parameter.

    Attributes:
        name_of_ref_class: Automatic reference class for
            UserProfileRefStructure
    """

    name_of_ref_class: NameOfClassUserProfileRefStructureType = field(
        default=NameOfClassUserProfileRefStructureType.USER_PROFILE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
