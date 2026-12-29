from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class LuggageLockerFacilityEnumeration(StrEnum):
    """
    Allowed values for Luggage Locker Facility.

    Attributes:
        OTHER:
        LOCKERS: pti23_17
        OVERSIZE_LOCKERS:
        LEFT_LUGGAGE_COUNTER:
        BIKE_RACK:
        CLOAKROOM:
    """

    OTHER = "other"
    LOCKERS = "lockers"
    OVERSIZE_LOCKERS = "oversizeLockers"
    LEFT_LUGGAGE_COUNTER = "leftLuggageCounter"
    BIKE_RACK = "bikeRack"
    CLOAKROOM = "cloakroom"
