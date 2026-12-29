from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .path_instruction import PathInstruction

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PathInstructionsRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of PATH INSTRUCTIONs.

    Attributes:
        path_instruction: PATH INSTRUCTION for a PATH LINK.
    """

    class Meta:
        name = "pathInstructions_RelStructure"

    path_instruction: Sequence[PathInstruction] = field(
        default_factory=list,
        metadata={
            "name": "PathInstruction",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
