from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class UsageEndEnumeration(StrEnum):
    """
    Allowed values for Usage End.
    """

    STANDARD_DURATION = "standardDuration"
    END_OF_CALENDAR_PERIOD = "endOfCalendarPeriod"
    END_OF_RIDE = "endOfRide"
    END_OF_TRIP = "endOfTrip"
    END_OF_FARE_DAY = "endOfFareDay"
    END_OF_FARE_PERIOD = "endOfFarePeriod"
    PRODUCT_EXPIRY = "productExpiry"
    PROFILE_EXPIRY = "profileExpiry"
    DEREGISTRATION = "deregistration"
    OTHER = "other"
