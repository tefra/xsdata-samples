from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ServiceJourneyPatternTypeEnumeration(StrEnum):
    """
    Allowed values for TYPE OF SERVICE JOURNEY PATTERN.

    Attributes:
        PASSENGER:
        GARAGE_RUN_OUT: INTERCHANGE is considered a possible connection
            between journeys.
        GARAGE_RUN_IN: INTERCHANGE is advertised to public as a possible
            connection between journeys.
        TURNING_MANOEUVRE: INTERCHANGE is actively managed as a possible
            connection between journeys and passengers are informed of
            real-time alterations.
        OTHER:
    """

    PASSENGER = "passenger"
    GARAGE_RUN_OUT = "garageRunOut"
    GARAGE_RUN_IN = "garageRunIn"
    TURNING_MANOEUVRE = "turningManoeuvre"
    OTHER = "other"
