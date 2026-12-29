from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_general_frame_member_ref_structure_type import (
    NameOfClassGeneralFrameMemberRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GeneralFrameMemberRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a GENERAL FRAME MEMBER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            GeneralFrameMemberRefStructure
    """

    name_of_ref_class: NameOfClassGeneralFrameMemberRefStructureType = field(
        default=NameOfClassGeneralFrameMemberRefStructureType.GENERAL_FRAME_MEMBER,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
