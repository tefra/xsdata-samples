from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_version_structure import (
    GroupOfEntitiesVersionStructure,
)
from .name_of_class import NameOfClass
from .object_refs_rel_structure import ObjectRefsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GeneralGroupOfEntitiesVersionStructure(GroupOfEntitiesVersionStructure):
    """
    Type for a GENERAL GROUP OF ENTITies.

    Attributes:
        members: Members of GROUP OF ENTITies.
        name_of_member_class: If group is homogeneous, name of CLASS of
            members.
    """

    class Meta:
        name = "GeneralGroupOfEntities_VersionStructure"

    members: ObjectRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    name_of_member_class: NameOfClass | None = field(
        default=None,
        metadata={
            "name": "nameOfMemberClass",
            "type": "Attribute",
        },
    )
