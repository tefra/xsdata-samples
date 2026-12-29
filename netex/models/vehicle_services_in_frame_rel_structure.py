from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .vehicle_service import VehicleService

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleServicesInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of VEHICLE SERVICEs.
    """

    class Meta:
        name = "vehicleServicesInFrame_RelStructure"

    vehicle_service: Sequence[VehicleService] = field(
        default_factory=list,
        metadata={
            "name": "VehicleService",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
