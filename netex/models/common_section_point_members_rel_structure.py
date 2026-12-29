from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .common_section_point_member import CommonSectionPointMember
from .line_section_point_member import LineSectionPointMember
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CommonSectionPointMembersRelStructure(
    StrictContainmentAggregationStructure
):
    """
    DEPRECATED - Type for a list of COMMON SECTION POINT MEMBERs.
    """

    class Meta:
        name = "commonSectionPointMembers_RelStructure"

    common_section_point_member: Sequence[
        LineSectionPointMember | CommonSectionPointMember
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "LineSectionPointMember",
                    "type": LineSectionPointMember,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "CommonSectionPointMember",
                    "type": CommonSectionPointMember,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
