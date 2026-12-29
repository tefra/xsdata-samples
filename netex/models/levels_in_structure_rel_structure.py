from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .level_in_structure import LevelInStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LevelsInStructureRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of ENTRANCEs.
    """

    class Meta:
        name = "levelsInStructure_RelStructure"

    level_in_structure: Sequence[LevelInStructure] = field(
        default_factory=list,
        metadata={
            "name": "LevelInStructure",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
