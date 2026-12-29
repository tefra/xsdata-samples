from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .spot_affinity import SpotAffinity

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotAffinitiesRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of SPOT AFFINITies.
    """

    class Meta:
        name = "spotAffinities_RelStructure"

    spot_affinity: Sequence[SpotAffinity] = field(
        default_factory=list,
        metadata={
            "name": "SpotAffinity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
