from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .default_dead_run_run_time import DefaultDeadRunRunTime
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DefaultDeadRunRunTimesRelStructure(
    StrictContainmentAggregationStructure
):
    """
    Type for a list of properties of DEFAULT DEAD RUN / RUN TIME.
    """

    class Meta:
        name = "defaultDeadRunRunTimes_RelStructure"

    default_dead_run_run_time: Sequence[DefaultDeadRunRunTime] = field(
        default_factory=list,
        metadata={
            "name": "DefaultDeadRunRunTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
