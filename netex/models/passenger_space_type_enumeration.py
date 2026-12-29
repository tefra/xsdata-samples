from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class PassengerSpaceTypeEnumeration(StrEnum):
    """
    Allowed values for TYPE OF PASSENGER SPACE.
    """

    SEATING_AREA = "seatingArea"
    PASSENGER_CABIN = "passengerCabin"
    VEHICLE_AREA = "vehicleArea"
    LUGGAGE_STORE = "luggageStore"
    CORRIDOR = "corridor"
    RESTAURANT = "restaurant"
    TOILET = "toilet"
    BATHROOM = "bathroom"
    OTHER = "other"
