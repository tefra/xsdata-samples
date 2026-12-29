from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .coupled_journey import CoupledJourney

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CoupledJourneysInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of COUPLED JOURNEYs.
    """

    class Meta:
        name = "coupledJourneysInFrame_RelStructure"

    coupled_journey: Sequence[CoupledJourney] = field(
        default_factory=list,
        metadata={
            "name": "CoupledJourney",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
