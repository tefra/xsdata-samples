from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .group_of_single_journeys import GroupOfSingleJourneys

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupsOfSingleJourneysRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of references to GROUPs OF SINGLE JOURNEYs.
    """

    class Meta:
        name = "groupsOfSingleJourneys_RelStructure"

    group_of_single_journeys: Sequence[GroupOfSingleJourneys] = field(
        default_factory=list,
        metadata={
            "name": "GroupOfSingleJourneys",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
