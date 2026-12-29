from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .online_service import OnlineService

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OnlineServicesRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of MOBILITY SERVICEs.
    """

    class Meta:
        name = "onlineServices_RelStructure"

    online_service: Sequence[OnlineService] = field(
        default_factory=list,
        metadata={
            "name": "OnlineService",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
