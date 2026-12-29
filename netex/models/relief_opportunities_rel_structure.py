from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .relief_opportunity import ReliefOpportunity
from .relief_opportunity_ref import ReliefOpportunityRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ReliefOpportunitiesRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of RELIEF OPPORTUNITies.
    """

    class Meta:
        name = "reliefOpportunities_RelStructure"

    relief_opportunity_ref_or_relief_opportunity: Sequence[
        ReliefOpportunityRef | ReliefOpportunity
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ReliefOpportunityRef",
                    "type": ReliefOpportunityRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ReliefOpportunity",
                    "type": ReliefOpportunity,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
