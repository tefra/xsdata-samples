from __future__ import annotations

from dataclasses import dataclass, field

from .deck_space_version_structure import DeckSpaceVersionStructure
from .luggage_spots_rel_structure import LuggageSpotsRelStructure
from .passenger_space_type_enumeration import PassengerSpaceTypeEnumeration
from .passenger_spots_rel_structure import PassengerSpotsRelStructure
from .passenger_vehicle_spots_rel_structure import (
    PassengerVehicleSpotsRelStructure,
)
from .spot_affinities_rel_structure import SpotAffinitiesRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerSpaceVersionStructure(DeckSpaceVersionStructure):
    """
    Type for a PASSENGER SPACE.

    Attributes:
        passenger_space_type: Classification of PASSENGER SPACE.
        standing_allowed: Whether standing is allowed in DECK SPACE.
        passenger_spots: PASSENGER SPOTs, i.e. seats in PASSENGER SPACE.
        luggage_spots: LUGGAGE SPOTS in PASSENGER SPACE.
        passenger_vehicle_spots: PASSENGER VEHICLE SPOTs in PASSENGER
            SPACE.
        spot_affinities: SPOT AFFINITies in PASSENGER SPACE.
    """

    class Meta:
        name = "PassengerSpace_VersionStructure"

    passenger_space_type: PassengerSpaceTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "PassengerSpaceType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    standing_allowed: bool | None = field(
        default=None,
        metadata={
            "name": "StandingAllowed",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    passenger_spots: PassengerSpotsRelStructure | None = field(
        default=None,
        metadata={
            "name": "passengerSpots",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    luggage_spots: LuggageSpotsRelStructure | None = field(
        default=None,
        metadata={
            "name": "luggageSpots",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    passenger_vehicle_spots: PassengerVehicleSpotsRelStructure | None = field(
        default=None,
        metadata={
            "name": "passengerVehicleSpots",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    spot_affinities: SpotAffinitiesRelStructure | None = field(
        default=None,
        metadata={
            "name": "spotAffinities",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
