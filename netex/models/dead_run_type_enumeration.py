from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class DeadRunTypeEnumeration(StrEnum):
    """
    Allowed values for DEAD RUN. type.

    Attributes:
        GARAGE_RUN_OUT: INTERCHANGE is considered a possible connection
            between journeys.
        GARAGE_RUN_IN: INTERCHANGE is advertised to public as a possible
            connection between journeys.
        TURNING_MANOEUVRE: INTERCHANGE is actively managed as a possible
            connection between journeys and passengers are informed of
            real-time alterations.
        OTHER:
    """

    GARAGE_RUN_OUT = "garageRunOut"
    GARAGE_RUN_IN = "garageRunIn"
    TURNING_MANOEUVRE = "turningManoeuvre"
    OTHER = "other"
