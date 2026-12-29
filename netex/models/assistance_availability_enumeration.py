from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class AssistanceAvailabilityEnumeration(StrEnum):
    """
    Allowed values for Assistance Availability.

    Attributes:
        NONE: Assistance is not available.
        AVAILABLE: Assistance is normally available.
        AVAILABLE_IF_BOOKED: Assistance is available if booked.
        AVAILABLE_AT_CERTAIN_TIMES: Assistance is available at certain
            times.
        AVAILABLE_DEPENDENT_ON_JOURNEY: Assistance is dependent on the
            journey.
        UNKNOWN: Not known if assistance is available.
    """

    NONE = "none"
    AVAILABLE = "available"
    AVAILABLE_IF_BOOKED = "availableIfBooked"
    AVAILABLE_AT_CERTAIN_TIMES = "availableAtCertainTimes"
    AVAILABLE_DEPENDENT_ON_JOURNEY = "availableDependentOnJourney"
    UNKNOWN = "unknown"
