from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import VersionedChildStructure
from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AbstractGroupMemberVersionedChildStructure(VersionedChildStructure):
    """
    Type for a GROUP OF ENTITY MEMBERs.

    Subclass this for specific member types.

    Attributes:
        description:
        order: Order of member within parent group. -v2.0
    """

    class Meta:
        name = "AbstractGroupMember_VersionedChildStructure"

    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
