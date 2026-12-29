from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .passenger_capacity import PassengerCapacity
from .vehicle_requirement_version_structure import (
    VehicleRequirementVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerCarryingRequirementVersionStructure(
    VehicleRequirementVersionStructure
):
    """
    Type for a PASSENGER CARRYING REQUIREMENT.

    Attributes:
        passenger_capacity:
        low_floor: Whether Vehicle is low floor to facilitate access by
            the mobility impaired.
        has_lift_or_ramp: Whether vehicle has lift or ramp to facilitate
            wheelchair access.
        has_hoist: Whether vehicle has hoist for wheelchair access.
        hoist_operating_radius: Distance from VEHICLE needed to operate
            hoist.
        boarding_height: Maximum step height to board. +v1.1
        gap_to_platform: Expected maximal gap between VEHICLE and
            platform. +v1.1
    """

    class Meta:
        name = "PassengerCarryingRequirement_VersionStructure"

    passenger_capacity: PassengerCapacity | None = field(
        default=None,
        metadata={
            "name": "PassengerCapacity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    low_floor: bool | None = field(
        default=None,
        metadata={
            "name": "LowFloor",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    has_lift_or_ramp: bool | None = field(
        default=None,
        metadata={
            "name": "HasLiftOrRamp",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    has_hoist: bool | None = field(
        default=None,
        metadata={
            "name": "HasHoist",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    hoist_operating_radius: Decimal | None = field(
        default=None,
        metadata={
            "name": "HoistOperatingRadius",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    boarding_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "BoardingHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    gap_to_platform: Decimal | None = field(
        default=None,
        metadata={
            "name": "GapToPlatform",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
