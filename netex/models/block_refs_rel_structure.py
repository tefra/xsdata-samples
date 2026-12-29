from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .block_ref import BlockRef
from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .train_block_ref import TrainBlockRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BlockRefsRelStructure(OneToManyRelationshipStructure):
    """
    A collection of one or more references to a BLOCK.
    """

    class Meta:
        name = "blockRefs_RelStructure"

    block_ref: Sequence[TrainBlockRef | BlockRef] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TrainBlockRef",
                    "type": TrainBlockRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BlockRef",
                    "type": BlockRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
