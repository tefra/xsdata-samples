from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .display_assignment import DisplayAssignment

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DisplayAssignmentsInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in DISPLAY ASSIGNMENTs.
    """

    class Meta:
        name = "displayAssignmentsInFrame_RelStructure"

    display_assignment: Sequence[DisplayAssignment] = field(
        default_factory=list,
        metadata={
            "name": "DisplayAssignment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
