from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .boarding_position import BoardingPosition
from .boarding_position_ref import BoardingPositionRef
from .containment_aggregation_structure import ContainmentAggregationStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BoardingPositionsRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of BOARDING POSITIONs.
    """

    class Meta:
        name = "boardingPositions_RelStructure"

    boarding_position_ref_or_boarding_position: Sequence[
        BoardingPositionRef | BoardingPosition
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "BoardingPositionRef",
                    "type": BoardingPositionRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BoardingPosition",
                    "type": BoardingPosition,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
