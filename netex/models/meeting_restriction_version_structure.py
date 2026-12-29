from __future__ import annotations

from dataclasses import dataclass, field

from .infrastructure_link_restriction_version_structure import (
    InfrastructureLinkRestrictionVersionStructure,
)
from .transport_type_ref_structure import TransportTypeRefStructure
from .vehicle_type_ref_structure import VehicleTypeRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MeetingRestrictionVersionStructure(
    InfrastructureLinkRestrictionVersionStructure
):
    """
    Type for MEETING RESTRICTION.

    Attributes:
        for_vehicle_type_ref: Type of vehicle that may use forwards
            direction of INFRASTRUCTURE LINK. For a meeting restriction
            this is for the forward sense of the link. For overtaking
            possibility this is for the overtaking vehicle.
        against_vehicle_type_ref: Type of vehicle that may use backwards
            direction of INFRASTRUCTURE LINK. For a meeting restriction
            this is for the vehicle going in the reverse sense of the
            link. For overtaking possibility this is for the vehicle
            being overtaken.
    """

    class Meta:
        name = "MeetingRestriction_VersionStructure"

    for_vehicle_type_ref: VehicleTypeRefStructure | None = field(
        default=None,
        metadata={
            "name": "ForVehicleTypeRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    against_vehicle_type_ref: TransportTypeRefStructure | None = field(
        default=None,
        metadata={
            "name": "AgainstVehicleTypeRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
