from __future__ import annotations

from dataclasses import dataclass, field

from .train_block_part_version_structure import TrainBlockPartVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainBlockPart(TrainBlockPartVersionStructure):
    """
    Part of a TRAIN BLOCK corresponding to a specific JOURNEY PART of the
    relevant JOURNEY of a TRAIN BLOCK.

    Note: Any train reversal, splitting, or joining operation marks the
    start of a new TRAIN BLOCK PART.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
