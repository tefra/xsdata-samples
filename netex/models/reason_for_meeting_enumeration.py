from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ReasonForMeetingEnumeration(StrEnum):
    """
    Allowed values for REASON FOR JOURNEY MEETING.

    Attributes:
        SERVICE_FACILITY: INTERCHANGE is considered a possible
            connection between journeys.
        JOINING: INTERCHANGE is advertised to public as a possible
            connection between journeys.
        TARIFF_SECTION: INTERCHANGE is actively managed as a possible
            connection between journeys and passengers are informed of
            real-time alterations.
        SPLITTING:
    """

    SERVICE_FACILITY = "serviceFacility"
    JOINING = "joining"
    TARIFF_SECTION = "tariffSection"
    SPLITTING = "splitting"
