from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class AccommodationFacilityEnumeration(StrEnum):
    """
    Allowed values for Accommodation Facility.
    """

    UNKNOWN = "unknown"
    STANDING = "standing"
    SEATING = "seating"
    FOLDING_SEAT = "foldingSeat"
    SLEEPER = "sleeper"
    SINGLE_SLEEPER = "singleSleeper"
    DOUBLE_SLEEPER = "doubleSleeper"
    SPECIAL_SLEEPER = "specialSleeper"
    COUCHETTE = "couchette"
    SINGLE_COUCHETTE = "singleCouchette"
    DOUBLE_COUCHETTE = "doubleCouchette"
    SPECIAL_SEATING = "specialSeating"
    RECLINING_SEATS = "recliningSeats"
    BABY_COMPARTMENT = "babyCompartment"
    FAMILY_CARRIAGE = "familyCarriage"
    RECREATION_AREA = "recreationArea"
    PANORAMA_COACH = "panoramaCoach"
    PULLMAN_COACH = "pullmanCoach"
    PUSHCHAIR = "pushchair"
    WHEELCHAIR = "wheelchair"
