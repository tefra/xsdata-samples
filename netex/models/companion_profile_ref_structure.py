from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_companion_profile_ref_structure_type import (
    NameOfClassCompanionProfileRefStructureType,
)
from .user_profile_ref_structure import UserProfileRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CompanionProfileRefStructure(UserProfileRefStructure):
    """
    Type for Reference to a COMPANION PROFILE usage parameter.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CompanionProfileRefStructure
    """

    name_of_ref_class: NameOfClassCompanionProfileRefStructureType = field(
        default=NameOfClassCompanionProfileRefStructureType.COMPANION_PROFILE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
