from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class AccessModeEnumeration(StrEnum):
    """
    Allowed values for Access MODEs for SITEs, VEHICLE MEETING POINTS and
    TRANSFER and for monomodal non-public transport OTHER LEG in TRIP.

    Attributes:
        FOOT:
        BICYCLE:
        BOAT:
        CAR:
        TAXI: Taxi can now be modeled as VEHICLE MODE as well.
        SHUTTLE:
        SKI:
        SKATE:
        MOTORCYCLE: +v2.0
        SCOOTER: +v2.0
        WHEELCHAIR: +v2.0
        ANIMAL_RIDE: +v2.0
    """

    FOOT = "foot"
    BICYCLE = "bicycle"
    BOAT = "boat"
    CAR = "car"
    TAXI = "taxi"
    SHUTTLE = "shuttle"
    SKI = "ski"
    SKATE = "skate"
    MOTORCYCLE = "motorcycle"
    SCOOTER = "scooter"
    WHEELCHAIR = "wheelchair"
    ANIMAL_RIDE = "animalRide"
