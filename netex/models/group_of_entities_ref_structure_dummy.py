from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class import NameOfClass
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfEntitiesRefStructureDummy(VersionOfObjectRefStructure):
    """
    Extending Type for a reference to a GROUP OF ENTITies.

    Attributes:
        name_of_member_class: Name of member class if homogeneous.
    """

    class Meta:
        name = "GroupOfEntitiesRefStructure_Dummy"

    name_of_member_class: NameOfClass | None = field(
        default=None,
        metadata={
            "name": "nameOfMemberClass",
            "type": "Attribute",
        },
    )
