from __future__ import annotations

from dataclasses import dataclass, field

from .class_ref_structure import ClassRefStructure
from .entity_in_version_structure import VersionedChildStructure
from .purpose_of_grouping_ref_structure import PurposeOfGroupingRefStructure
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupConstraintMemberVersionedChildStructure(VersionedChildStructure):
    """
    Type for a Group of Entities Constraint Member.

    Specifies an allowed class to include in a group.

    Attributes:
        purpose_of_grouping_ref: Reference to a PURPOSE OF GROUPING to
            which this member belongs. If given by context, it does not
            need to be specified.
        member_class_ref: Allowed Class of Entity.
        member_type_of_value_ref: Allowed type of Entity.
    """

    class Meta:
        name = "GroupConstraintMember_VersionedChildStructure"

    purpose_of_grouping_ref: PurposeOfGroupingRefStructure | None = field(
        default=None,
        metadata={
            "name": "PurposeOfGroupingRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    member_class_ref: ClassRefStructure = field(
        metadata={
            "name": "MemberClassRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    member_type_of_value_ref: TypeOfValueRefStructure | None = field(
        default=None,
        metadata={
            "name": "MemberTypeOfValueRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
