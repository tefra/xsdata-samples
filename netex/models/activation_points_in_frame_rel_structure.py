from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .activation_point import ActivationPoint
from .beacon_point import BeaconPoint
from .containment_aggregation_structure import ContainmentAggregationStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ActivationPointsInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of ACTIVATION POINTs.
    """

    class Meta:
        name = "activationPointsInFrame_RelStructure"

    activation_point_dummy: Sequence[BeaconPoint | ActivationPoint] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "BeaconPoint",
                    "type": BeaconPoint,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ActivationPoint",
                    "type": ActivationPoint,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
