from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .common_vehicle_service_version_structure import (
    CommonVehicleServiceVersionStructure,
)
from .fleet_refs_rel_structure import FleetRefsRelStructure
from .vehicle_rental_ref import VehicleRentalRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleRentalServiceVersionStructure(
    CommonVehicleServiceVersionStructure
):
    """
    Type for VEHICLE RENTAL SERVICE.

    Attributes:
        vehicle_rental_ref:
        maximum_rental_period: Maximum time period for rental;
        minimum_rental_period: Minimum time period for rental;
        rental_policy_url: Rental policy URL.
        fleets: fleets used by service
    """

    class Meta:
        name = "VehicleRentalService_VersionStructure"

    vehicle_rental_ref: VehicleRentalRef = field(
        metadata={
            "name": "VehicleRentalRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    maximum_rental_period: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumRentalPeriod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_rental_period: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MinimumRentalPeriod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    rental_policy_url: str | None = field(
        default=None,
        metadata={
            "name": "RentalPolicyUrl",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    fleets: FleetRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
