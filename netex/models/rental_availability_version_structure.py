from __future__ import annotations

from dataclasses import dataclass, field

from .log_entry_version_structure import LogEntryVersionStructure
from .parking_ref import ParkingRef
from .recharging_station_ref import RechargingStationRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RentalAvailabilityVersionStructure(LogEntryVersionStructure):
    """
    Type for a RENTAL AVAILABILITY.

    Attributes:
        parking_ref:
        is_operational: Whether the parking is currently operational.
        is_renting: Whether the parking is currently renting out
            vehicles.
        is_accepting_returns: Whether the parking is currently accepting
            returned vehicles.
        available_vehicles: Number of vehicles available for rental at
            the site.
        disabled_vehicles: Number of disabled vehicles not available for
            rental at the site.
        available_docks: Number of docks available to accept vehicle
            returns.
        disabled_docks: Number of empty but disabled dock points at the
            site.
    """

    class Meta:
        name = "RentalAvailability_VersionStructure"

    parking_ref: RechargingStationRef | ParkingRef = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "RechargingStationRef",
                    "type": RechargingStationRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ParkingRef",
                    "type": ParkingRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        }
    )
    is_operational: bool | None = field(
        default=None,
        metadata={
            "name": "IsOperational",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    is_renting: bool | None = field(
        default=None,
        metadata={
            "name": "IsRenting",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    is_accepting_returns: bool | None = field(
        default=None,
        metadata={
            "name": "IsAcceptingReturns",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    available_vehicles: int | None = field(
        default=None,
        metadata={
            "name": "AvailableVehicles",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    disabled_vehicles: int | None = field(
        default=None,
        metadata={
            "name": "DisabledVehicles",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    available_docks: int | None = field(
        default=None,
        metadata={
            "name": "AvailableDocks",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    disabled_docks: int | None = field(
        default=None,
        metadata={
            "name": "DisabledDocks",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
