from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .group_of_lines import GroupOfLines

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupsOfLinesInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of GROUP OF LINEs.
    """

    class Meta:
        name = "groupsOfLinesInFrame_RelStructure"

    group_of_lines: Sequence[GroupOfLines] = field(
        default_factory=list,
        metadata={
            "name": "GroupOfLines",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
