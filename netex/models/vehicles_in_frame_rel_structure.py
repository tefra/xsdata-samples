from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .vehicle import Vehicle

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclesInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of VEHICLEs.

    NB Slight break v2.0 v2 Vehicle Element moved to.
    """

    class Meta:
        name = "vehiclesInFrame_RelStructure"

    vehicle: Sequence[Vehicle] = field(
        default_factory=list,
        metadata={
            "name": "Vehicle",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
