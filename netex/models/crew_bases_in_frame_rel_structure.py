from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .crew_base import CrewBase

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CrewBasesInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of CREW BASEs.
    """

    class Meta:
        name = "crewBasesInFrame_RelStructure"

    crew_base: Sequence[CrewBase] = field(
        default_factory=list,
        metadata={
            "name": "CrewBase",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
