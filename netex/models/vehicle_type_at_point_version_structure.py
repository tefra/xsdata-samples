from __future__ import annotations

from dataclasses import dataclass, field

from .network_restriction_version_structure import (
    NetworkRestrictionVersionStructure,
)
from .transport_type_ref_structure import TransportTypeRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleTypeAtPointVersionStructure(NetworkRestrictionVersionStructure):
    """
    Type for a VEHICLE TYPE AT POINT.

    Attributes:
        for_vehicle_type_ref: Type of VEHICLE to which NETWORK
            RESTRICTION applies.
        capacity: Number of vehicles allowed at a point at a given time.
    """

    class Meta:
        name = "VehicleTypeAtPoint_VersionStructure"

    for_vehicle_type_ref: TransportTypeRefStructure = field(
        metadata={
            "name": "ForVehicleTypeRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    capacity: int | None = field(
        default=None,
        metadata={
            "name": "Capacity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
