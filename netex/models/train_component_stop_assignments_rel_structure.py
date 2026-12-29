from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .train_component_stop_assignment import TrainComponentStopAssignment

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainComponentStopAssignmentsRelStructure(
    ContainmentAggregationStructure
):
    """
    Type for containment in frame of TRAIN COMPONENT STOP ASSIGNMENTs.
    """

    class Meta:
        name = "trainComponentStopAssignments_RelStructure"

    train_component_stop_assignment: Sequence[TrainComponentStopAssignment] = (
        field(
            default_factory=list,
            metadata={
                "name": "TrainComponentStopAssignment",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
                "min_occurs": 1,
            },
        )
    )
