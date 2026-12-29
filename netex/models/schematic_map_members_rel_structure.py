from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .schematic_map_member_versioned_child_structure import (
    SchematicMapMemberVersionedChildStructure,
)
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SchematicMapMembersRelStructure(StrictContainmentAggregationStructure):
    """
    Type for a list of SCHEMATIC MAP.

    Attributes:
        schematic_map_member: An element linked to a SCHEMATIC MAP
            MEMBER.
    """

    class Meta:
        name = "schematicMapMembers_RelStructure"

    schematic_map_member: Sequence[
        SchematicMapMemberVersionedChildStructure
    ] = field(
        default_factory=list,
        metadata={
            "name": "SchematicMapMember",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
