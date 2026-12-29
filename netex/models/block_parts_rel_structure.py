from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .block_part import BlockPart
from .block_part_ref import BlockPartRef
from .containment_aggregation_structure import ContainmentAggregationStructure
from .train_block_part import TrainBlockPart
from .train_block_part_ref import TrainBlockPartRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BlockPartsRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of BLOCK PARTs.
    """

    class Meta:
        name = "blockParts_RelStructure"

    choice: Sequence[
        TrainBlockPartRef | BlockPartRef | BlockPart | TrainBlockPart
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TrainBlockPartRef",
                    "type": TrainBlockPartRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BlockPartRef",
                    "type": BlockPartRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BlockPart",
                    "type": BlockPart,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TrainBlockPart",
                    "type": TrainBlockPart,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
