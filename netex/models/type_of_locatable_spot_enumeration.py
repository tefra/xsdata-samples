from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class TypeOfLocatableSpotEnumeration(StrEnum):
    """
    Allowed values for type of passenger space.
    """

    SEAT = "seat"
    BED = "bed"
    STANDING_SPACE = "standingSpace"
    WHEELCHAIR_SPACE = "wheelchairSpace"
    PUSHCHAIR_SPACE = "pushchairSpace"
    LUGGAGE_SPACE = "luggageSpace"
    BICYCLE_SPACE = "bicycleSpace"
    VEHICLE_SPACE = "vehicleSpace"
    SPECIAL_SPACE = "specialSpace"
    OTHER = "other"
