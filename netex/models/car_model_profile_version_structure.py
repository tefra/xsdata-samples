from __future__ import annotations

from dataclasses import dataclass, field

from .transmission_enumeration import TransmissionEnumeration
from .vehicle_model_profile_version_structure import (
    VehicleModelProfileVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CarModelProfileVersionStructure(VehicleModelProfileVersionStructure):
    """
    Type for a CAR MODEL PROFILE.

    Attributes:
        seats: Number of seats.
        doors: Number of doors on VEHICLE of VEHICLE MODEL.
        transmission: Type of gear transmission
        cruise_control: Whether there is cruise-control
        sat_nav: Whether VEHICLE has satellite navigation.
        air_conditioning: Whether VEHICLE has removable chains.
        convertible: Whether vehicle is convertible
        usb_power_sockets: Whether VEHICLE has UsbPowerSockets.
        winter_tyres: Whether VEHICLE has winter tyres.
        chains: Whether vehicle has removable chains.
        trailer_hitch: Whether VEHICLE has a trailer hitch.
        roof_rack: Whether VEHICLE has a roof rack.
        cycle_rack: Whether VEHICLE has a cycle rack.
        ski_rack: Whether VEHICLE has a ski rack.
    """

    class Meta:
        name = "CarModelProfile_VersionStructure"

    seats: int | None = field(
        default=None,
        metadata={
            "name": "Seats",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    doors: int | None = field(
        default=None,
        metadata={
            "name": "Doors",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    transmission: TransmissionEnumeration | None = field(
        default=None,
        metadata={
            "name": "Transmission",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    cruise_control: bool | None = field(
        default=None,
        metadata={
            "name": "CruiseControl",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    sat_nav: bool | None = field(
        default=None,
        metadata={
            "name": "SatNav",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    air_conditioning: bool | None = field(
        default=None,
        metadata={
            "name": "AirConditioning",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    convertible: bool | None = field(
        default=None,
        metadata={
            "name": "Convertible",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    usb_power_sockets: bool | None = field(
        default=None,
        metadata={
            "name": "UsbPowerSockets",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    winter_tyres: bool | None = field(
        default=None,
        metadata={
            "name": "WinterTyres",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    chains: bool | None = field(
        default=None,
        metadata={
            "name": "Chains",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    trailer_hitch: bool | None = field(
        default=None,
        metadata={
            "name": "TrailerHitch",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    roof_rack: bool | None = field(
        default=None,
        metadata={
            "name": "RoofRack",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    cycle_rack: bool | None = field(
        default=None,
        metadata={
            "name": "CycleRack",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    ski_rack: bool | None = field(
        default=None,
        metadata={
            "name": "SkiRack",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
