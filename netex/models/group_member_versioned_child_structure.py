from __future__ import annotations

from dataclasses import dataclass, field

from .abstract_group_member_versioned_child_structure import (
    AbstractGroupMemberVersionedChildStructure,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupMemberVersionedChildStructure(
    AbstractGroupMemberVersionedChildStructure
):
    """
    Type for a General purpose member of a GROUP OF ENTITies.

    Attributes:
        group_ref: Parent GROUP OF ENTITies to which this member assigns
            service - If given by context, can be omitted.
        member_object_ref: Reference to a member of the group.
    """

    class Meta:
        name = "GroupMember_VersionedChildStructure"

    group_ref: VersionOfObjectRefStructure | None = field(
        default=None,
        metadata={
            "name": "GroupRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    member_object_ref: VersionOfObjectRefStructure = field(
        metadata={
            "name": "MemberObjectRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
