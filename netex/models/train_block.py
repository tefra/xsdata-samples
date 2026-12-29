from __future__ import annotations

from dataclasses import dataclass, field

from .train_block_version_structure import TrainBlockVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainBlock(TrainBlockVersionStructure):
    """
    The vehicle work required by a train-based JOURNEY or sequence of
    JOURNEYs, from the time it leaves a PARKING POINT after parking until
    its next return to park at a PARKING POINT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
