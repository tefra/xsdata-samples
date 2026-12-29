from __future__ import annotations

from dataclasses import dataclass, field

from .common_vehicle_service_version_structure import (
    CommonVehicleServiceVersionStructure,
)
from .vehicle_pooling_ref import VehiclePoolingRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePoolingServiceVersionStructure(
    CommonVehicleServiceVersionStructure
):
    """
    Type for VEHICLE POOLING SERVICE.

    Attributes:
        vehicle_pooling_ref:
        pooling_policy_url: URL for info on Pooling policy.
    """

    class Meta:
        name = "VehiclePoolingService_VersionStructure"

    vehicle_pooling_ref: VehiclePoolingRef = field(
        metadata={
            "name": "VehiclePoolingRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    pooling_policy_url: str | None = field(
        default=None,
        metadata={
            "name": "PoolingPolicyUrl",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
