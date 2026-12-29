from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .common_vehicle_service_version_structure import (
    CommonVehicleServiceVersionStructure,
)
from .fleet_refs_rel_structure import FleetRefsRelStructure
from .vehicle_sharing_ref import VehicleSharingRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleSharingServiceVersionStructure(
    CommonVehicleServiceVersionStructure
):
    """
    Type for VEHICLE SHARING SERVICE.

    Attributes:
        vehicle_sharing_ref:
        sharing_policy_url: URL for info on Sharing policy.
        minimum_sharing_period: Minimum time period for sharing.
        maximum_sharing_period: Maximum time period for sharing.
        floating_vehicles: Whether vehicles are floating of issued from
            fixed stations.
        fleets: FLEETs used by service
    """

    class Meta:
        name = "VehicleSharingService_VersionStructure"

    vehicle_sharing_ref: VehicleSharingRef = field(
        metadata={
            "name": "VehicleSharingRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    sharing_policy_url: str | None = field(
        default=None,
        metadata={
            "name": "SharingPolicyUrl",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_sharing_period: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MinimumSharingPeriod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_sharing_period: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumSharingPeriod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    floating_vehicles: bool | None = field(
        default=None,
        metadata={
            "name": "FloatingVehicles",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    fleets: FleetRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
