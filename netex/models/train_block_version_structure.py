from __future__ import annotations

from dataclasses import dataclass, field

from .block_version_structure import BlockVersionStructure
from .coupled_journeys_rel_structure import CoupledJourneysRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainBlockVersionStructure(BlockVersionStructure):
    """
    Type for TRAIN BLOCK.

    Attributes:
        coupled_journeys: JOURNEYS making up BLOCK.
    """

    class Meta:
        name = "TrainBlock_VersionStructure"

    coupled_journeys: CoupledJourneysRelStructure | None = field(
        default=None,
        metadata={
            "name": "coupledJourneys",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
